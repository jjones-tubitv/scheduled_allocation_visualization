# 🚀 START HERE

## Welcome to the Schedule and Phase Allocation Tool!

This tool helps you identify overallocation conflicts in your Statsig experiments.

---

## ⚡ Get Started in 10 Seconds

### The Absolute Easiest Way:

**Just run the local server:**

```bash
cd "Experiment Scheduler"
./start.sh
```

Then open **http://localhost:8000** in your browser.

### What You Can Do:
- Try the date range pickers to focus on specific time periods
- Select a segment (try "⚠️ Roku ∩ Power Users" or "⚠️ iOS ∩ Power Users" – they have conflicts)
- Click experiments in the legend to show/hide them
- Check the conflict panel below the chart
- Click "Population Data" tab to see segment hierarchy
- Try the team and layer filters

---

## 🔧 Alternative: Static HTML Demo

If you just want a quick look without a server:

1. Double‑click `allocation_visualizer.html`
2. The tool opens with embedded dummy data (no CSV or API needed)

---

## 🔴 Want to Use Live Statsig Data?

1. Set your Console API key:
   ```bash
   export STATSIG_CONSOLE_API_KEY='your-key'
   ```
2. Run:
   ```bash
   ./start.sh --statsig
   ```
3. Open **http://localhost:8000**

---

## 📖 What to Read Next

### If you want to start immediately:
→ You're done! Just run `./start.sh` and explore

### If you have 5 minutes:
→ Read [QUICK_START.md](QUICK_START.md)

### If you want to understand everything:
→ Read [README.md](README.md)

### If you want to see what's included:
→ Read [DELIVERY_SUMMARY.md](DELIVERY_SUMMARY.md)

### If you're lost:
→ Read [INDEX.md](INDEX.md)

---

## 🎯 Your Data

I've analyzed your sample data and found **critical conflicts**:

**November 11-12:** 150% allocation on Roku ∩ Power Users  
⚠️ **Action Required!**

See [CONFLICT_ANALYSIS.md](CONFLICT_ANALYSIS.md) for details and recommendations.

---

## 💡 Quick Tips

1. **⚠️ Flag in dropdown** - Segments marked with ⚠️ have conflicts
2. **Click legend items** - Show/hide experiments by clicking their names in the legend
3. **Select different segments** - Each may have different conflicts
4. **Hover over the chart** - See exact allocations for each experiment
5. **Top of the stack** - Should stay below red threshold
6. **Red shaded zone** - Appears when you have overallocation

---

## 🆘 Having Issues?

- **Can't start server?** → Make sure Python 3 is installed
- **Port already in use?** → Something is using port 8000
- **No data showing?** → Check CSV file is in same folder
- **More help?** → See QUICK_START.md troubleshooting section

---

## 📁 Project Files

```
📊 Web Apps:
   - allocation_visualizer.html (double-click to open)
   - visualizer_dynamic.html (needs server)

🚀 Launchers:
   - start.sh (run this!)
   - serve_visualizer.py (manual server start)

📚 Documentation:
   - START_HERE.md (this file)
   - QUICK_START.md (5 min read)
   - README.md (complete guide)
   - VISUAL_GUIDE.md (how to read the UI)
   - CONFLICT_ANALYSIS.md (your data analysis)
   - SOLUTION_OVERVIEW.md (technical details)
   - INDEX.md (file reference)
   - DELIVERY_SUMMARY.md (what was built)

📊 Data:
   - Example Statsig Scheduling Phases - Sheet1.csv
```

---

## ✅ You're Ready!

Everything is set up and ready to use. Just run:

```bash
./start.sh
```

And open **http://localhost:8000** in your browser.

---

*Questions? Check [QUICK_START.md](QUICK_START.md) or [README.md](README.md)*

