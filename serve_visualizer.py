#!/usr/bin/env python3
"""
Experiment Allocation Visualizer Server

This script serves the allocation visualizer.
Usage: 
  python serve_visualizer.py           (use local CSV data only)
  python serve_visualizer.py --statsig (use Statsig API; requires STATSIG_CONSOLE_API_KEY)
Then open: http://localhost:8000
"""

import http.server
import socketserver
import json
import csv
import os
import sys
import argparse
from urllib.parse import urlparse, parse_qs
from pathlib import Path
import urllib.request
import urllib.error

PORT = 8000
SCRIPT_DIR = Path(__file__).parent
USE_DEMO_DATA = True
STATSIG_API_KEY = os.environ.get('STATSIG_CONSOLE_API_KEY', '')

def fetch_statsig_api(endpoint, method='GET', data=None):
    """Fetch data from Statsig Console API"""
    if not STATSIG_API_KEY:
        return {'error': 'No API key configured'}
    
    base_url = 'https://statsigapi.net/console/v1'
    url = f'{base_url}/{endpoint.lstrip("/")}'
    
    headers = {
        'STATSIG-API-KEY': STATSIG_API_KEY,
        'Content-Type': 'application/json'
    }
    
    print(f"Fetching from Statsig: {method} {url}")
    
    try:
        if method == 'GET':
            req = urllib.request.Request(url, headers=headers, method='GET')
        else:
            req = urllib.request.Request(url, data=json.dumps(data).encode() if data else None, 
                                        headers=headers, method=method)
        
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            print(f"✓ Success: {result.get('message', 'OK')}")
            return result
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if hasattr(e, 'read') else ''
        print(f"✗ HTTP Error {e.code}: {e.reason}")
        if error_body:
            print(f"  Response: {error_body}")
        return {'error': f'HTTP {e.code}: {e.reason}'}
    except Exception as e:
        print(f"✗ Error fetching from Statsig API: {e}")
        return {'error': str(e)}

def get_statsig_experiments():
    """Fetch experiments from Statsig API with pagination"""
    print("Fetching experiments from Statsig API...")
    
    all_experiments = []
    page = 1
    has_more = True
    
    # Paginate through all results
    while has_more:
        print(f"Fetching page {page}...")
        result = fetch_statsig_api(f'/experiments?page={page}&limit=100')
        
        if 'error' in result:
            print(f"Error fetching experiments: {result['error']}")
            break
        
        # Check if we got data
        if 'data' not in result or not isinstance(result['data'], list):
            print("No experiment data found in API response")
            break
        
        page_data = result['data']
        all_experiments.extend(page_data)
        print(f"  Retrieved {len(page_data)} experiments (total so far: {len(all_experiments)})")
        
        # Check pagination info to see if there are more pages
        pagination = result.get('pagination', {})
        current_page = pagination.get('page', page)
        total_pages = pagination.get('totalPages', 1)
        
        if current_page >= total_pages or len(page_data) == 0:
            has_more = False
        else:
            page += 1
    
    print(f"Total experiments fetched: {len(all_experiments)}")
    
    experiments_data = []
    
    for exp in all_experiments:
        try:
            # Extract basic info
            exp_name = exp.get('name', exp.get('id', 'Unknown'))
            exp_id = exp.get('id', '')
            status = exp.get('status', 'unknown')
            layer_id = exp.get('layerID')
            
            # Get timing info
            start_time = exp.get('startTime')
            end_time = exp.get('endTime')
            duration = exp.get('duration', 14)  # Default 14 days
            created_time = exp.get('createdTime')
            
            # Handle experiments without start time (not yet launched)
            # Use created time as a fallback so we include ALL experiments
            if not start_time:
                if created_time:
                    start_time = created_time
                    print(f"Using created time for '{exp_name}' (not yet started)")
                else:
                    # Use current time as last resort
                    from datetime import datetime
                    start_time = int(datetime.now().timestamp() * 1000)
                    print(f"Using current time for '{exp_name}' (no timing info)")
            
            # Calculate end time if not provided
            if not end_time:
                # Add duration days to start time
                from datetime import datetime, timedelta
                start_dt = datetime.fromtimestamp(start_time / 1000)  # Statsig uses milliseconds
                end_dt = start_dt + timedelta(days=duration)
                end_time = int(end_dt.timestamp() * 1000)
            
            # Get allocation
            allocation = exp.get('allocation', 100)
            
            # Determine target segment
            target = determine_experiment_target(exp)
            
            # Get layer name (or use ID)
            layer = layer_id if layer_id else 'No Layer'
            
            # Format dates for our system
            start_str = format_statsig_timestamp(start_time)
            end_str = format_statsig_timestamp(end_time) if end_time else format_statsig_timestamp(start_time)
            
            # Get creator info
            creator_name = exp.get('creatorName') or exp.get('creatorEmail') or 'Unknown'
            
            # For now, create a single phase per experiment
            # TODO: Check if there's a way to get actual phases from Statsig
            experiments_data.append({
                'experiment': exp_name,
                'phase': 'Phase 1',
                'target': target,
                'start': start_str,
                'end': end_str,
                'allocation': f"{allocation}%",
                'layer': layer,
                'creator': creator_name
            })
            
            print(f"Loaded experiment: {exp_name} ({target}, {allocation}%)")
            
        except Exception as e:
            print(f"Error processing experiment {exp.get('name', 'unknown')}: {e}")
            continue
    
    print(f"Total experiments loaded: {len(experiments_data)}")
    return experiments_data


def determine_experiment_target(exp):
    """
    Determine the target segment for an experiment based on:
    - targetApps
    - targetingGateID
    - inlineTargetingRulesJSON
    """
    target_parts = []
    
    # Check target apps
    target_apps = exp.get('targetApps', [])
    if target_apps and len(target_apps) > 0:
        # TODO: Map target app IDs to names
        # For now, just use the first one
        target_parts.append(f"App:{target_apps[0]}")
    
    # Check targeting gate
    targeting_gate_id = exp.get('targetingGateID', '')
    if targeting_gate_id:
        # TODO: Fetch gate details to get actual targeting
        target_parts.append(f"Gate:{targeting_gate_id}")
    
    # Check inline targeting rules
    inline_rules = exp.get('inlineTargetingRulesJSON', '{}')
    if inline_rules and inline_rules != '{}':
        # TODO: Parse inline rules to determine segments
        target_parts.append("Custom Targeting")
    
    # If no specific targeting, it's "All"
    if not target_parts:
        return "All"
    
    return " - ".join(target_parts)


def format_statsig_timestamp(timestamp_ms):
    """Convert Statsig timestamp (milliseconds) to our format (YYYY-MM-DD HH:MM)"""
    from datetime import datetime
    if not timestamp_ms:
        return ""
    dt = datetime.fromtimestamp(timestamp_ms / 1000)
    return dt.strftime('%Y-%m-%d %H:%M')

def get_statsig_layers():
    """Fetch layers from Statsig with pagination"""
    print("Extracting unique layers from experiments...")
    
    all_experiments = []
    page = 1
    has_more = True
    
    # Paginate through all results
    while has_more:
        result = fetch_statsig_api(f'/experiments?page={page}&limit=100')
        
        if 'error' in result:
            break
        
        page_data = result.get('data', [])
        all_experiments.extend(page_data)
        
        # Check pagination
        pagination = result.get('pagination', {})
        current_page = pagination.get('page', page)
        total_pages = pagination.get('totalPages', 1)
        
        if current_page >= total_pages or len(page_data) == 0:
            has_more = False
        else:
            page += 1
    
    layers_set = set()
    layers = []
    
    # Extract unique layer IDs from experiments (only those with actual layers)
    for exp in all_experiments:
        layer_id = exp.get('layerID')
        if layer_id and layer_id not in layers_set:
            layers_set.add(layer_id)
            layers.append({
                'id': layer_id,
                'name': layer_id  # TODO: Fetch layer names from /layers endpoint if needed
            })
    
    print(f"Found {len(layers)} layers")
    return layers

def get_statsig_population_data():
    """Fetch population data from Pulse reports"""
    # This would integrate with Pulse API
    result = fetch_statsig_api('/pulse/population')
    if 'error' in result:
        return []
    return result.get('data', [])

class VisualizerHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(SCRIPT_DIR), **kwargs)
    
    def do_GET(self):
        parsed_path = urlparse(self.path)
        
        # Log API requests
        if parsed_path.path.startswith('/api/'):
            print(f"API Request: {parsed_path.path}")
        
        # API endpoint to get experiments
        if parsed_path.path == '/api/experiments':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            try:
                if USE_DEMO_DATA:
                    # Load from CSV
                    csv_path = SCRIPT_DIR / 'Example Statsig Scheduling Phases - Sheet1.csv'
                    experiments = []
                    with open(csv_path, 'r') as f:
                        reader = csv.DictReader(f)
                        for row in reader:
                            experiments.append({
                                'experiment': row['Experiment'],
                                'phase': row['Phase'],
                                'target': row['Target'],
                                'start': row['Start'],
                                'end': row['End'],
                                'allocation': row['Allocation'],
                                'layer': 'Default Layer',
                                'creator': 'Demo User'
                            })
                else:
                    # Fetch from Statsig API
                    experiments = get_statsig_experiments()
                
                self.wfile.write(json.dumps(experiments).encode())
            except Exception as e:
                error_response = {'error': str(e)}
                self.wfile.write(json.dumps(error_response).encode())
        
        # API endpoint to get layers
        elif parsed_path.path == '/api/layers':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            try:
                if USE_DEMO_DATA:
                    # Demo mode: single default layer
                    layers = [{'id': 'default', 'name': 'Default Layer'}]
                else:
                    # Live mode: fetch from Statsig
                    layers = get_statsig_layers()
                
                self.wfile.write(json.dumps(layers).encode())
            except Exception as e:
                error_response = {'error': str(e)}
                self.wfile.write(json.dumps(error_response).encode())
        
        # API endpoint to get population data
        elif parsed_path.path == '/api/population':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            try:
                if USE_DEMO_DATA:
                    # Load from CSV
                    csv_path = SCRIPT_DIR / 'Example Statsig Scheduling Phases - Population.csv'
                    population_data = []
                    with open(csv_path, 'r') as f:
                        reader = csv.DictReader(f)
                        for row in reader:
                            population_data.append({
                                'population': row['Population'],
                                'segment': row['Segment'],
                                'percent': row['Percent of Population']
                            })
                else:
                    population_data = get_statsig_population_data()
                
                self.wfile.write(json.dumps(population_data).encode())
            except Exception as e:
                error_response = {'error': str(e)}
                self.wfile.write(json.dumps(error_response).encode())
        
        # Serve the main HTML file
        elif parsed_path.path == '/' or parsed_path.path == '':
            print(f"Serving main page: visualizer_dynamic.html")
            self.path = '/visualizer_dynamic.html'
            return super().do_GET()
        
        else:
            return super().do_GET()
    
    def log_message(self, format, *args):
        """Override to customize logging"""
        # Only log errors and API calls
        if '/api/' in args[0] or self.command == 'ERROR':
            super().log_message(format, *args)
    
    def log_message(self, format, *args):
        # Custom logging
        print(f"[{self.log_date_time_string()}] {format % args}")

def main():
    global USE_DEMO_DATA
    
    parser = argparse.ArgumentParser(description='Experiment Allocation Visualizer Server')
    parser.add_argument('--statsig', action='store_true',
                       help='Use Statsig API instead of local CSV data')
    parser.add_argument('--port', type=int, default=PORT,
                       help=f'Port to run server on (default: {PORT})')
    args = parser.parse_args()
    
    # Default: local demo data (CSV). --statsig flips to Statsig/API mode.
    USE_DEMO_DATA = not args.statsig
    port = args.port
    
    with socketserver.TCPServer(("", port), VisualizerHandler) as httpd:
        mode = "LOCAL MODE (CSV)" if USE_DEMO_DATA else "STATSIG MODE (API)"
        api_key_status = "Not Set" if not STATSIG_API_KEY else f"Set ({STATSIG_API_KEY[:10]}...)"
        
        print(f"╔═══════════════════════════════════════════════════════════╗")
        print(f"║  Experiment Allocation Visualizer Server Running          ║")
        print(f"╠═══════════════════════════════════════════════════════════╣")
        print(f"║  Mode: {mode:<51} ║")
        print(f"║  URL: http://localhost:{port:<42} ║")
        if not USE_DEMO_DATA:
            print(f"║  Statsig API Key: {api_key_status:<39} ║")
            if not STATSIG_API_KEY:
                print(f"║  ⚠️  Set STATSIG_CONSOLE_API_KEY environment variable    ║")
        print(f"║  Press Ctrl+C to stop                                     ║")
        print(f"╚═══════════════════════════════════════════════════════════╝")
        print()
        
        if not USE_DEMO_DATA and not STATSIG_API_KEY:
            print("WARNING: Running in STATSIG mode but no API key set!")
            print("Set environment variable: export STATSIG_CONSOLE_API_KEY='your-key'")
            print()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\nShutting down server...")
            httpd.shutdown()

if __name__ == "__main__":
    main()

