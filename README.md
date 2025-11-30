# Schedule and Phase Allocation Tool

This tool helps identify overallocation conflicts in Statsig experiments across different audience segments.

## 📚 Documentation

### Getting Started
- **[QUICK_START.md](QUICK_START.md)** - 30-second guide to get started
- **[START_HERE.md](START_HERE.md)** - Absolute beginner guide
- **[DEMO_VS_LIVE_MODE.md](DEMO_VS_LIVE_MODE.md)** - Understanding demo and live modes

### Using the Tool
- **[VISUAL_GUIDE.md](VISUAL_GUIDE.md)** - Visual walkthrough of the interface and how to read charts
- **[WEIGHTED_ALLOCATION_EXPLAINED.md](WEIGHTED_ALLOCATION_EXPLAINED.md)** - How population-weighted allocations work
- **[POPULATION_AWARE_ANALYSIS.md](POPULATION_AWARE_ANALYSIS.md)** - Understanding population-based insights
- **[CONFLICT_ANALYSIS.md](CONFLICT_ANALYSIS.md)** - Detailed analysis of conflicts in sample data

### Technical Documentation
- **[SOLUTION_OVERVIEW.md](SOLUTION_OVERVIEW.md)** - Technical deep-dive and implementation details
- **[STATSIG_API_INTEGRATION.md](STATSIG_API_INTEGRATION.md)** - Statsig Console API integration guide
- **[STATSIG_IMPLEMENTATION_TODO.md](STATSIG_IMPLEMENTATION_TODO.md)** - Implementation tasks for live mode

### Reference
- **[INDEX.md](INDEX.md)** - Complete file reference and navigation guide
- **[DELIVERY_SUMMARY.md](DELIVERY_SUMMARY.md)** - What was delivered
- **[README.md](README.md)** - This file (feature overview and usage guide)

## Quick Start

**🚀 FASTEST:** Just double-click `allocation_visualizer.html` (no server needed!)

**🔧 For Development (local CSV):** Run `./start.sh` and open http://localhost:8000

**🔴 For Live Statsig API:** Set `STATSIG_CONSOLE_API_KEY`, run `./start.sh --statsig`, open http://localhost:8000

**📖 For detailed instructions, see [HOW_TO_RUN.md](HOW_TO_RUN.md)**

### Option 1: Standalone HTML (No Server Required) ✅ EASIEST
```
Just double-click: allocation_visualizer.html
```
- All demo data embedded
- Works offline
- No setup required
- All features included

### Option 2: Server Mode - Local CSV (Recommended)
```bash
./start.sh
```
Then open: http://localhost:8000

- Uses CSV files
- Easy to update data
- No API key needed

### Option 3: Server Mode - Live (Statsig API)
```bash
export STATSIG_CONSOLE_API_KEY='your-key'
./start.sh --statsig
```
Then open: http://localhost:8000

- ✅ Fetches live experiments from Statsig
- ✅ Extracts teams and layers automatically
- ⚠️ Basic implementation (single phase per experiment)
- Requires Console API key

**See [STATSIG_API_QUICKSTART.md](STATSIG_API_QUICKSTART.md) for setup guide**

### Option 2: Static Version (No Server Required)
1. Open `allocation_visualizer.html` in your web browser
2. The visualization will automatically load the embedded experiment data

### Option 3: Python Server (manual)
```bash
python3 serve_visualizer.py           # local CSV
# or
python3 serve_visualizer.py --statsig  # Statsig API
```
Then open http://localhost:8000 - automatically loads data from your CSV file

## Features

### 📊 Interactive Stacked Area Chart
- **X-axis**: Timeline showing dates of experiment phases
- **Y-axis**: Allocation percentage (0-100%+)
- **Stacked areas**: Each experiment's allocation shown as a filled area, stacking to show total
- **Step pattern**: Allocation stays constant during each phase, then jumps vertically at phase boundaries (rectangular blocks)
- **Red dashed line**: 100% threshold indicator
- **Red shaded zone**: Area above 100% highlighted when overallocation occurs

### 🎯 Segment Analysis
The dropdown allows you to analyze different audience segments:
- **All**: Baseline - all users
- **Roku**: Roku platform users
- **iOS**: iOS platform users
- **Power Users**: Power user segment
- **Roku ∩ Power Users**: Intersection of Roku AND Power Users
- **⚠️ Flag**: Segments with conflicts are marked with a warning icon

### ⚠️ Conflict Detection
Conflicts are highlighted in multiple ways:
- **⚠️ Warning icon** in segment dropdown for segments with conflicts
- **Red text** for segments with overallocation
- **Red shaded zone** on chart above 100%
- Detailed conflict information in the panel below the chart

### 🎛️ Filtering Controls

#### Date Range Filter
- **Start Date & Time picker**: Select when to begin analysis
- **End Date & Time picker**: Select when to end analysis
- Only shows experiments that overlap with the selected date range
- End date automatically constrained to be after start date

#### Team Filter
- Select specific team or "All Teams"
- Only shows experiments from selected team
- Useful for team-specific analysis

#### Layer Filter
- Select specific layer or "All Layers"
- Only shows experiments from selected layer
- Ensures you're analyzing experiments in the same layer

### 🎨 Legend Controls
Use the interactive legend to show/hide experiments:
- **Click** any experiment name in the legend to hide it
- **Click again** to show it
- **Double-click** to isolate a single experiment
- Helpful for focusing on specific experiment combinations

### 📑 Tabbed Interface

#### Allocation Analysis Tab (Default)
- Main visualization and conflict detection
- All filtering and analysis controls
- Stacked area chart
- Conflict and population panels

#### Population Data Tab
- View segment hierarchy and relationships
- See population percentages for each segment
- Understand how segments relate to each other
- Shows both relative (% of parent) and absolute (% of all users) percentages

### 📊 Population-Aware Weighted Allocation

The tool now uses population data to calculate **accurate, weighted allocations**:

- **Weighted allocation calculations** - Shows actual impact on each segment based on population overlap
- **Population percentages** shown in segment dropdown (e.g., "Roku (30% of users)")
- **Impact analysis panel** showing which experiments affect the selected segment
- **Absolute population calculations** - e.g., "Roku Power Users" = 20% of Roku × 30% of All = 6% of total users
- **Smart hover tooltips** - Show both effective allocation and base allocation when they differ

#### How Weighting Works

When viewing a segment, allocations are weighted by population overlap:

**Example: Viewing "All" segment**
- Experiment A targets "Roku" (30% of users) at 50% allocation
- **Effective allocation on "All" = 50% × 30% = 15%**
- This means 15% of total users are exposed (the 50% of the 30% who are Roku users)

**Example: Viewing "Roku" segment**
- Experiment B targets "Roku - Power Users" (20% of Roku) at 60% allocation
- **Effective allocation on "Roku" = 60% × 20% = 12%**
- This means 12% of Roku users are exposed (the 60% of the 20% who are Power Users)

See [WEIGHTED_ALLOCATION_EXPLAINED.md](WEIGHTED_ALLOCATION_EXPLAINED.md) for detailed explanation.

#### Population Data
Based on the population CSV:
- **All**: 100% (everyone)
- **Roku**: 30% of all users
- **Roku Power Users**: 20% of Roku users (6% of all users)
- **iOS**: 30% of all users
- **Power Users**: 20% of all users

### 🔍 Segment Intersection Logic

The tool automatically handles complex targeting scenarios with population awareness:

#### Example: Overlapping Segments with Population Awareness
```
Experiment A: Roku at 50% allocation
Experiment B: Roku - Power Users at 60% allocation
Experiment C: All at 30% allocation
```

**Population Impact:**
- Roku = 30% of all users
- Roku Power Users = 20% of Roku users = 6% of all users

**When analyzing "Roku ∩ Power Users" (6% of total users):**
- ✅ Experiment A applies (targets Roku, which includes Roku Power Users) → 50%
- ✅ Experiment B applies (directly targets Roku Power Users) → 60%
- ✅ Experiment C applies (targets All) → 30%
- **Total: 140%** → CONFLICT!

**Key Insight:** Even though Roku Power Users are only 6% of total users, those users experience 140% allocation because they match the targeting criteria of all three experiments. This is a real conflict that needs to be resolved.

#### Hierarchy Rules
1. **"All"** targets apply to every segment
2. **Platform-specific** (Roku, iOS) targets apply to all users on that platform
3. **Compound segments** (e.g., "Roku - Power Users") create intersections
4. More specific targeting is properly accounted for in intersection analysis

## Understanding the Visualization

### Color Coding
- **Individual experiments**: Unique colors for easy identification
- **Black dashed line**: Total allocation
- **Red dotted line**: 100% safety threshold
- **Red background**: Conflict details panel (when conflicts exist)
- **Green background**: No conflicts message

### Conflict Panel
When overallocation is detected, you'll see:
- Date range of the conflict
- Affected segment
- Peak allocation percentage
- Contributing experiments and their individual allocations

## How to Use

1. **Select a segment** from the first dropdown to analyze a specific audience
2. **Select/deselect experiments** in the second dropdown to see their combined impact
3. **Look for red warnings** (⚠️) to quickly identify problematic experiments
4. **Review the conflict panel** below the chart for detailed information
5. **Hover over data points** for specific allocation values

## Example Scenarios

### Scenario 1: Simple Conflict
- Experiment A: Roku at 60%
- Experiment B: Roku at 50%
- **Result**: 110% allocation on Roku segment → Conflict

### Scenario 2: Intersection Conflict
- Experiment A: Roku Power Users at 60%
- Experiment B: All Users at 30%
- Experiment C: Roku at 30%
- **Result**: When viewing "Roku ∩ Power Users", total is 120% → Conflict

### Scenario 3: Phase-based Conflicts
- Experiment A Phase 1: Roku at 20% (Nov 1-5)
- Experiment A Phase 2: Roku at 80% (Nov 5-10)
- Experiment B: All at 30% (Nov 1-30)
- **Result**: Conflict only during Phase 2 (110%)

## Tips for Optimization

1. **Reduce phase allocations** where conflicts appear
2. **Adjust timing** to avoid overlapping high-allocation phases
3. **Use more specific targeting** to reduce intersection conflicts
4. **Consider using different layers** in Statsig for experiments that conflict

## CSV Format

Your CSV file should have the following columns:
```
Experiment,Phase,Target,Start,End,Allocation
```

- **Experiment**: Name of the experiment (e.g., "Experiment A")
- **Phase**: Phase identifier (e.g., "Phase 1", "Phase 2")
- **Target**: Audience segment (e.g., "All", "Roku", "iOS", "Roku - Power Users")
- **Start**: Start date and time (format: "YYYY-MM-DD HH:MM")
- **End**: End date and time (format: "YYYY-MM-DD HH:MM")
- **Allocation**: Percentage allocation (e.g., "30%", "50%")

### Supported Target Formats
- `All` - Targets all users
- `Platform` - Single platform (e.g., "Roku", "iOS", "Android")
- `Segment` - Single segment (e.g., "Power Users", "Premium")
- `Platform - Segment` - Intersection (e.g., "Roku - Power Users")
- Multiple segments can be combined with " - " separator

## Updating Data

To analyze different experiments:
1. Update the `Example Statsig Scheduling Phases - Sheet1.csv` file
2. If using the server version, just refresh the page
3. If using the static version, you'll need to update the embedded data or use file upload

## Technical Notes

- The tool calculates all possible segment intersections based on your targeting
- Allocation percentages are cumulative for overlapping experiments
- Conflicts are detected on a daily basis
- The visualization updates in real-time as you change selections

