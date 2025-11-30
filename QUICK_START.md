# Quick Start Guide

## 🚀 Getting Started (10 seconds)

### Method 1: Standalone File (Easiest - NO Server) ⭐
**Just double-click:** `allocation_visualizer.html`

- Opens directly in browser
- No setup required
- Zero dependencies
- Works offline
- All features included

### Method 2: Server Mode with Local CSV Data
```bash
./start.sh
```
Then open: http://localhost:8000

- Uses CSV files
- Server required
- Easy to update data

### Method 3: Server Mode with Statsig API
```bash
export STATSIG_CONSOLE_API_KEY='your-key'
./start.sh --statsig
```
Then open: http://localhost:8000

- Live Statsig data
- API integration in progress
- Requires API key

### Method 4: Manual Server Start
```bash
# Local CSV
python3 serve_visualizer.py

# Statsig mode
export STATSIG_CONSOLE_API_KEY='your-key'
python3 serve_visualizer.py --statsig
```

---

## 📋 Essential Commands

| Action | Command |
|--------|---------|
| Start server | `./start.sh` or `python3 serve_visualizer.py` |
| View in browser | Open `http://localhost:8000` |
| Stop server | Press `Ctrl+C` in terminal |
| Update data | Edit CSV file, refresh browser |

---

## 🎯 How to Use

### 1️⃣ Select a Segment
Choose from the dropdown:
- **All** - Baseline view
- **Roku** - Roku platform users
- **iOS** - iOS platform users
- **⚠️ Roku ∩ Power Users** - Intersection (has conflicts - note the flag!)

### 2️⃣ Show/Hide Experiments
Click experiment names in the legend (right side of chart):
- **Click once** to hide an experiment
- **Click again** to show it
- **Double-click** to show only that experiment

### 3️⃣ Read the Chart
- **Colored stacked areas** = Individual experiments (stacked)
- **Top of the stack** = Total allocation
- **Red dashed line** = 100% threshold
- **Red shaded zone** = Overallocation area (CONFLICT!)
- **Stack above red line** = CONFLICT!

### 4️⃣ Review Conflicts
Check the panel below the chart for:
- Conflict dates
- Peak allocation %
- Contributing experiments

---

## ⚠️ Conflict Indicators

| Indicator | Meaning | Action |
|-----------|---------|--------|
| ⚠️ in segment dropdown | Segment has conflicts | Review and adjust |
| Stack > 100% | Overallocation | Reduce allocations |
| Red shaded zone | Chart area above 100% | Visual conflict indicator |
| Red background panel | Conflicts detected | See recommendations |
| Green background panel | No conflicts | Safe to proceed |

---

## 🔧 Common Tasks

### Task: Find All Conflicts
1. Select "All" in segment dropdown
2. Keep all experiments selected
3. Look for ⚠️ warnings
4. Switch through segments to find specific conflicts

### Task: Check Specific Overlap
1. Deselect all experiments
2. Select only the 2-3 experiments you want to compare
3. Choose the relevant segment
4. Review the combined total line

### Task: Fix a Conflict
1. Note which experiments contribute (from conflict panel)
2. Note the date range
3. In your CSV:
   - Reduce allocation percentages, OR
   - Adjust start/end dates, OR
   - Change targeting
4. Refresh the page
5. Verify conflict is resolved

---

## 📊 Reading the Data

### Hover Over Chart
- See exact date
- See allocation %
- See which experiments are active

### Stacked Areas
- **Rectangular blocks** = Each phase shown as a flat area (allocation stays constant)
- **Vertical jumps** = Phase transitions (allocation changes)
- **Area expands** = Allocation increased for new phase
- **Area shrinks** = Allocation decreased for new phase
- **No area** = Experiment not active or doesn't apply to segment
- **Top of stack** = Total allocation across all experiments

### Total Allocation (Top of Stack)
- The highest edge of the stacked areas
- **Should stay below 100%** (red dashed line)
- If above 100% = red zone appears = conflict!

---

## 💡 Pro Tips

### Tip 1: Start Broad
Begin with "All" segment, then drill down to specific segments

### Tip 2: Isolate Issues
Deselect experiments one at a time to find the main contributor

### Tip 3: Check Intersections
Always check compound segments (e.g., "Roku ∩ Power Users") as they often have hidden conflicts

### Tip 4: Phase Awareness
Remember that experiments can have multiple phases with different allocations

### Tip 5: Use the Summary
The yellow summary box tells you total conflicts across all segments

---

## 📁 File Locations

| File | Purpose | When to Edit |
|------|---------|--------------|
| `*.csv` | Experiment data | When scheduling changes |
| `allocation_visualizer.html` | Standalone tool | Never (or to embed different data) |
| `visualizer_dynamic.html` | Dynamic tool | Never |
| `serve_visualizer.py` | Server script | Never (unless extending) |

---

## 🆘 Troubleshooting

### Problem: "Address already in use"
**Solution:** Port 8000 is busy
```bash
# Find what's using port 8000
lsof -i :8000
# Kill it or use different port in serve_visualizer.py
```

### Problem: "File not found" in browser
**Solution:** Make sure you're in the correct directory
```bash
cd "/Users/jjones/Documents/Dev/Experiment Scheduler"
python3 serve_visualizer.py
```

### Problem: Chart not showing
**Solution:** 
1. Check browser console (F12) for errors
2. Make sure JavaScript is enabled
3. Try a different browser

### Problem: No data visible
**Solution:**
1. Verify CSV file is in the same folder
2. Check CSV format matches expected columns
3. Verify the server is reading the correct CSV file

### Problem: Wrong conflicts shown
**Solution:**
1. Verify segment selection is correct
2. Check that all experiments you want to include are selected
3. Review CSV data for typos in Target column

---

## 🎓 Understanding Segments

### Simple Segments
- `All` = Everyone (100% of users)
- `Roku` = All Roku users (~X% of all users)
- `iOS` = All iOS users (~Y% of all users)

### Compound Segments (Intersections)
- `Roku ∩ Power Users` = Users who are BOTH Roku AND Power Users
- This is a subset of both "Roku" and "Power Users"
- Smaller audience but more specific targeting

### Hierarchy
```
All (largest)
├── Roku
│   └── Roku ∩ Power Users (smallest)
└── Power Users
```

### Allocation Rules
- If you target "All" at 30%, everyone gets 30%
- If you target "Roku" at 50%, only Roku users get 50%
- If you target "Roku ∩ Power Users" at 60%, only that intersection gets 60%
- **Total must not exceed 100% for any segment!**

---

## 📈 CSV Format Reference

```csv
Experiment,Phase,Target,Start,End,Allocation
Experiment A,Phase 1,Roku,2025-11-01 0:00,2025-11-03 0:00,10%
```

| Column | Format | Example |
|--------|--------|---------|
| Experiment | Text | "Experiment A" |
| Phase | Text | "Phase 1" |
| Target | Segment | "Roku", "All", "Roku - Power Users" |
| Start | YYYY-MM-DD HH:MM | 2025-11-01 0:00 |
| End | YYYY-MM-DD HH:MM | 2025-11-30 0:00 |
| Allocation | Percentage | "30%" |

**Note:** Use " - " (space-dash-space) to separate compound targets

---

## ✅ Pre-Launch Checklist

Before launching experiments:
- [ ] No conflicts showing in visualization
- [ ] All critical segments checked (especially intersections)
- [ ] All phases reviewed for each experiment
- [ ] Total allocation stays below 100% for all dates
- [ ] Experiment dates don't have unexpected overlaps
- [ ] Allocation percentages match your experiment plan
- [ ] CSV data verified for accuracy

---

*For detailed information, see README.md and SOLUTION_OVERVIEW.md*

