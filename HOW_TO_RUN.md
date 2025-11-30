# How to Run the Visualizer

There are **two ways** to use the Experiment Allocation Visualizer:

---

## Option 1: Standalone HTML (No Server Required) ✅ RECOMMENDED FOR DEMO

### File: `allocation_visualizer.html`

**How to Run:**
1. Open `allocation_visualizer.html` directly in your web browser
   - Double-click the file in Finder/Explorer
   - OR drag it into your browser
   - OR right-click → Open With → Browser

**Features:**
- ✅ All demo data embedded (no external files needed)
- ✅ Works offline
- ✅ No server required
- ✅ No API calls
- ✅ Team and layer filters (display only - not functional in demo)
- ✅ Date range filters with datetime pickers (fully functional)
- ✅ Tabbed interface (Allocation / Population Data)
- ✅ All visualization features
- ✅ Conflict detection
- ✅ Population-weighted calculations
- ✅ Population Data tab shows raw CSV data

**When to Use:**
- Quick demos
- Testing features
- Offline usage
- Sharing with others (just send them the HTML file)
- No server setup wanted

**Limitations:**
- Data is hardcoded (can't load custom CSVs without editing file)
- No live Statsig integration
- Team/layer filters are display-only (don't filter in demo mode)

---

## Option 2: Server Mode (With Python Server)

### Files: `serve_visualizer.py` + `visualizer_dynamic.html`

**How to Run:**

### Local CSV Mode (default):
```bash
./start.sh
```
Then open: http://localhost:8000

**OR:**
```bash
python3 serve_visualizer.py
```

### Statsig Mode (live API):
```bash
export STATSIG_CONSOLE_API_KEY='your-key'
./start.sh --statsig
```

**OR:**
```bash
export STATSIG_CONSOLE_API_KEY='your-key'
python3 serve_visualizer.py --statsig
```

**Features:**
- ✅ All features from standalone version
- ✅ Can load custom CSV files
- ✅ Framework for Statsig API integration
- ✅ Dynamic data loading

**When to Use:**
- Want to load different CSV files without editing HTML
- Preparing for Statsig API integration
- Need dynamic data updates
- Building for production

**Requirements:**
- Python 3
- Server must be running
- Need to open browser to localhost:8000

---

## Quick Comparison

| Feature | Standalone HTML | Server Mode (CSV) | Server Mode (Statsig) |
|---------|----------------|-------------------|-----------------------|
| **Setup** | None | `./start.sh` | `./start.sh --statsig` + API key |
| **Internet Required** | No | No | Yes (for API) |
| **Server Required** | No | Yes | Yes |
| **Data Source** | Embedded | CSV Files | Statsig API |
| **Custom CSV** | Manual edit | Easy | N/A |
| **Offline** | ✅ Yes | ✅ Yes | ❌ No |
| **API Integration** | ❌ No | ❌ No | ⏳ In Progress |

---

## Recommendation

### For Quick Testing & Demos:
**Use the standalone HTML file** - just double-click `allocation_visualizer.html`

- Fastest to start
- No setup needed
- Works offline
- Has all features
- Perfect for demos

### For Development & API Integration:
**Use server mode** - run `./start.sh --demo`

- Easier to update data (edit CSV files)
- Framework ready for Statsig API
- Better for iterative development

---

## Troubleshooting

### Standalone HTML

**Problem:** Chart doesn't load

**Solution:**
1. Make sure you're opening in a modern browser (Chrome, Firefox, Safari, Edge)
2. Check browser console (F12) for errors
3. Try a different browser

**Problem:** Features don't work

**Solution:**
- Make sure JavaScript is enabled
- Try clearing cache and reloading
- Download a fresh copy of the file

### Server Mode

**Problem:** "Loading experiment data..." stuck

**Solution:**
1. Check server is running (should see output in terminal)
2. Make sure you're visiting http://localhost:8000
3. Check browser console (F12) for errors
4. See [DEBUGGING.md](DEBUGGING.md)

**Problem:** Port already in use

**Solution:**
```bash
# Use a different port
python3 serve_visualizer.py --demo --port 3000
# Then visit http://localhost:3000
```

**Problem:** API endpoints failing

**Solution:**
- Make sure you ran with `--demo` flag
- Check CSV files exist in same directory
- See [DEBUGGING.md](DEBUGGING.md)

---

## Summary

**🎯 For most users:** Just open `allocation_visualizer.html` - it's the easiest!

**🔧 For developers:** Use `./start.sh --demo` for easier data updates and API prep.

**🔴 For production:** Use `./start.sh` (no --demo) once Statsig API is implemented.

---

*Both versions have identical features. The only difference is how data is loaded.*

