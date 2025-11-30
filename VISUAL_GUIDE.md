# Visual Guide - What You'll See

This guide describes what the visualization looks like and how to interpret it.

## 🖥️ Main Interface

### Layout Overview

```
┌─────────────────────────────────────────────────────────────┐
│  🔬 Experiment Allocation Risk Visualizer                   │
│  Statsig Experiment Scheduling - Identify Overallocation... │
├─────────────────────────────────────────────────────────────┤
│  ⚠️ SUMMARY BOX (Yellow Background)                         │
│  Analysis Summary:                                          │
│  Analyzing 5 experiment(s) across segment: Roku ∩ Power... │
│  (6.0% of total population)                                │
├─────────────────────────────────────────────────────────────┤
│  [DROPDOWN: Select Segment with population %]              │
│  💡 Tip: Click items in the legend to show/hide experiments │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  📊 INTERACTIVE STACKED AREA CHART                          │
│  (See detailed description below)                          │
│  Legend on the right → Click to show/hide experiments      │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│  📊 POPULATION IMPACT ANALYSIS (Blue Background)            │
│  Shows which experiments affect this segment and why       │
│  Lists overlapping targeting criteria                      │
├─────────────────────────────────────────────────────────────┤
│  ⚠️ CONFLICT PANEL (Red/Green Background)                   │
│  Allocation Conflicts Detected / No Allocation Conflicts   │
│  (Detailed conflict information)                           │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 The Stacked Area Chart (Detailed)

### Chart Components

```
Allocation Timeline - Roku ∩ Power Users
  ↑
  │ 150% ├─────────────────────────────────────
  │      │  ░░░░░░░░░ RED ZONE (Overallocation)
  │      │  ░░░░░░⚠️░░░░░░░░░░░░
A │ 120% ├──────────░░░┌▓▓▓▓▓┐░░░──────────
L │      │  ░░░░░░░░░│▓▓▓▓▓▓▓│░░░░         
L │      │  ░░░░░░░░░│▓▓▓▓▓▓▓│░░░░        
O │ 100% ├───────────┴─────────┴────────  ← Red Threshold
C │      │    ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓       
A │  80% ├────▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓────────
T │      │    ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   Exp C   
I │  60% ├────▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓────────
O │      │    ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓    (All)  
N │  40% ├────▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓────────
  │      │    ▓▓▓┌▒▒▒▒▒▒▒▒▒▒┐▒▒▒▒▓▓     
% │ 20% ├────▒▒▒│▒▒▒▒▒▒▒▒▒▒│▒▒▒▒▒▒────────
  │      │    ▒▒▒│▒▒▒▒▒▒▒▒▒▒│▒▒▒▒▒▒ Exp B
  │  0% ├────┌▓▓┴──────────┴▓▓▓▓▓▓─────────
      └──┬────┬────┬────┬────┬────┬────┬───→
         Nov  Nov  Nov  Nov  Nov  Nov  Nov    Time
         1    4    7    10   13   16   19
         
         Exp A (bottom)
         
Note: Rectangular blocks show allocation stays constant
      during each phase, then jumps at phase boundaries

Legend:
▒▒▒▒ Stacked Area    = Each experiment's allocation
▓▓▓▓ Filled Area     = Visual representation of allocation
░░░░ Red Zone        = Area above 100% (overallocation)
──── Red Dashed      = 100% Threshold
```

### Reading the Chart

**Stacked Areas:**
- Each colored area represents one experiment's allocation
- Areas stack on top of each other
- **The top of the stack = total allocation**
- Easy to see how much each experiment contributes
- **Step pattern**: Allocation stays flat until the next phase starts, then jumps vertically
- Creates rectangular "blocks" that represent each phase duration

**Individual Experiment Areas:**
- Height of each colored section shows that experiment's allocation
- Area goes to 0% when experiment is inactive
- Rectangular shape shows allocation is constant during each phase
- Vertical jumps indicate phase transitions
- Hover to see exact values for each experiment

**Total Allocation (Top of Stack):**
- The highest point of the stacked areas
- Most important visual to watch
- Should stay below the red threshold

**100% Threshold (Red Dashed Line):**
- Warning line
- Stack going above this = conflict!

**Red Shaded Zone:**
- Appears automatically when allocation exceeds 100%
- Visual danger indicator
- Makes conflicts immediately obvious

**Hover Information:**
```
┌──────────────────────┐
│ Experiment B         │
│ Date: 2025-11-11     │
│ Allocation: 100%     │
└──────────────────────┘
```

---

## 🎛️ Control Panel

### Segment Selector

```
┌──────────────────────────────────┐
│ Select Segment to Analyze:       │
├──────────────────────────────────┤
│ All Segments (Baseline)      ▼  │
│ ─────────────────────────────    │
│ All Segments (Baseline)          │
│ Roku                             │
│ iOS                              │
│ Power Users                      │
│ ⚠️ Roku ∩ Power Users   ← Conflict│
└──────────────────────────────────┘
💡 Tip: Click items in the legend to show/hide experiments
```

**What it does:** 
- Changes which audience segment you're analyzing
- Chart updates to show only relevant experiments
- **⚠️ Flag** indicates this segment has conflicts

**What the symbols mean:**
- ⚠️ = Segment has allocation conflicts (shown in red)

### Legend Controls (Interactive)

```
Legend (on the right side of chart):
┌─────────────────────┐
│ ■ Experiment A      │ ← Click to hide/show
│ ■ Experiment B      │
│ ■ Experiment C      │
│ ■ Expeirment D      │
│ ■ Expeirment E      │
│ ─ 100% Threshold    │
└─────────────────────┘
```

**How to use:**
- **Single click** on experiment name: Hide/show that experiment
- **Double click** on experiment name: Show ONLY that experiment (hide all others)
- **Single click** on hidden item: Show it again
- Click on 100% Threshold to hide/show the red line

---

## 📋 Information Panels

### Summary Panel (Yellow)

```
┌──────────────────────────────────────────────────┐
│ Analysis Summary:                                │
│ Analyzing 5 experiment(s) across segment:        │
│ Roku ∩ Power Users                              │
│ Total conflicts detected across all segments:   │
│ 6 day(s)                                        │
└──────────────────────────────────────────────────┘
```

**Tells you:**
- How many experiments you're viewing
- Which segment you're analyzing
- Total number of conflict days across all segments

### Conflict Panel - WITH Conflicts (Red)

```
┌──────────────────────────────────────────────────┐
│ ⚠️ Allocation Conflicts Detected                 │
├──────────────────────────────────────────────────┤
│ 11/4/2025 - 11/6/2025 - Segment: Roku ∩ Power...│
│ Peak Allocation: 110% (exceeds 100%)            │
│ Contributing Experiments:                        │
│   Experiment A (50%), Experiment B (30%),       │
│   Experiment C (30%)                            │
├──────────────────────────────────────────────────┤
│ 11/11/2025 - 11/12/2025 - Segment: Roku ∩ Powe..│
│ Peak Allocation: 150% (exceeds 100%)            │
│ Contributing Experiments:                        │
│   Experiment B (100%), Experiment C (30%),      │
│   Expeirment E (10%)                            │
└──────────────────────────────────────────────────┘
```

**Tells you:**
- Exact dates of conflicts
- Which segment has the conflict
- Peak allocation percentage
- Which experiments contribute

### Conflict Panel - NO Conflicts (Green)

```
┌──────────────────────────────────────────────────┐
│ ✓ No Allocation Conflicts                       │
│                                                  │
│ All allocations are within acceptable limits    │
│ for this segment.                               │
└──────────────────────────────────────────────────┘
```

**Means:**
- Safe to proceed
- No overallocation in this segment
- Total never exceeds 100%

### Population Impact Panel (Blue)

```
┌──────────────────────────────────────────────────────┐
│ 📊 Population Impact Analysis                        │
│                                                      │
│ Roku ∩ Power Users represents 6.0% of total users.  │
│                                                      │
│ Experiments affecting these users:                  │
│                                                      │
│ ┌──────────────────────────────────────────────┐   │
│ │ Experiment A targeting: Roku                 │   │
│ └──────────────────────────────────────────────┘   │
│ ┌──────────────────────────────────────────────┐   │
│ │ Experiment B targeting: Roku - Power Users   │   │
│ └──────────────────────────────────────────────┘   │
│ ┌──────────────────────────────────────────────┐   │
│ │ Experiment C targeting: All                  │   │
│ └──────────────────────────────────────────────┘   │
│                                                      │
│ ℹ️ Note: Users in "Roku ∩ Power Users" may see     │
│ multiple experiments if they match overlapping       │
│ targeting criteria...                               │
└──────────────────────────────────────────────────────┘
```

**Tells you:**
- What percentage of total users are in this segment
- Which experiments affect users in this segment
- Why each experiment applies (via targeting)
- Helps understand overlap and potential conflicts

---

## 🎨 Color Coding

### Status Colors

| Color | Meaning | Where You'll See It |
|-------|---------|-------------------|
| 🟡 Yellow | Information/Warning | Summary panel background |
| 🔴 Red | Conflicts detected | Conflict panel, threshold line, experiment names |
| 🟢 Green | All clear | No conflicts panel |
| ⚫ Black | Total allocation | Black dashed line on chart |
| 🔵 Blue/Various | Individual experiments | Chart lines |

### Visual Hierarchy

```
🔴 RED = URGENT - Fix these conflicts
  ↓
🟡 YELLOW = ATTENTION - Review this information
  ↓
🟢 GREEN = GOOD - Safe to proceed
```

---

## 🖱️ Interactive Elements

### What You Can Click/Hover

**On the Chart:**
- **Hover over lines** → See exact values
- **Hover over points** → See date and allocation
- **Zoom** → Click and drag to zoom into a date range
- **Pan** → Shift + drag to move around
- **Reset** → Double-click to reset view

**On Controls:**
- **Segment dropdown** → Click to select different segment
- **Experiment checkboxes** → Click to show/hide experiments
- **Select all/none** → Ctrl+click on first item (browser dependent)

---

## 📱 Responsive Behavior

### Desktop View (Recommended)
- Full chart width
- All controls visible
- Legend on the right side
- Optimal experience

### Tablet View
- Chart adjusts to width
- Controls may stack
- Still fully functional

### Mobile View
- Chart scales down
- May need to scroll
- Pinch to zoom on chart
- Best in landscape orientation

---

## 🎯 Visual Indicators of Problems

### Healthy Experiment Schedule

```
Chart looks like:
  ↑
  │ 100% ├──────────────────────────────
  │      │     (Red threshold line)     
  │  80% ├─────▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓────────
  │      │     ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓          
  │  60% ├─────▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓────────
  │      │     ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  Stack stays
  │  40% ├─────▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓─  below 100%
  │      │     ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓          
  │  20% ├─────▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓────────
  │      │     ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓          
  │   0% ├──────────────────────────────
       └────────────────────────────→
```

**Indicators:**
- ✅ Top of stack stays below red threshold
- ✅ No red shaded zone above 100%
- ✅ Green "No Conflicts" panel
- ✅ No red warnings in experiment list
- ✅ Summary shows "0 conflicts"

### Problematic Experiment Schedule

```
Chart looks like:
  ↑
  │ 150% ├────░░░░/▓▓▓▓▓\░░░────────
  │      │    ░░░/▓▓▓▓▓▓▓\░░  RED ZONE!
  │ 120% ├────░░/▓▓▓▓▓▓▓▓▓\░─────────
  │      │    ░/▓▓▓▓▓▓▓▓▓▓▓\░  ← PROBLEM!
  │ 100% ├────────────────────────────
  │      │   ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   (Threshold)
  │  80% ├───▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓─────────
  │      │   ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓           
  │  60% ├───▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓─────────
  │      │   ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  Stack exceeds
  │   0% ├──────────────────────────────
       └────────────────────────────→
```

**Indicators:**
- ❌ Top of stack goes above red threshold
- ❌ Red shaded zone appears (░░░)
- ❌ Red "Conflicts Detected" panel
- ❌ Red ⚠️ warnings in experiment list
- ❌ Summary shows conflict count

---

## 🔍 Detailed Examination Views

### Scenario 1: Everything Selected
**Shows:** Full picture of all experiments
**Use for:** Initial assessment
**Look for:** Overall conflict patterns

### Scenario 2: Only Conflicting Experiments
**Shows:** Just the problematic experiments
**Use for:** Understanding the source of conflicts
**Look for:** Overlapping high-allocation periods

### Scenario 3: Single Experiment
**Shows:** One experiment across all its phases
**Use for:** Understanding individual experiment behavior
**Look for:** Phase transitions, allocation changes

---

## 💡 Visual Tips

### Tip 1: Color Patterns
If you see a large area spanning the full width → probably "All" targeting experiment

### Tip 2: Sudden Jumps
Vertical jumps in the stack edge = phase transitions with different allocations

### Tip 3: Missing Areas
No colored area for an experiment = doesn't apply to current segment

### Tip 4: Parallel Stack Edges
Stack edges moving together = likely same phase transitions across experiments

### Tip 5: Stack Height Behavior
If top of stack is smooth → consistent total allocation
If top of stack is jagged → many phase changes
If stack touches red line → at capacity (100%)
If stack breaks through red line → CONFLICT!

---

## 🎭 Real Examples from Sample Data

### Example 1: The Critical Peak (Nov 11-12)

```
What you'll see on "Roku ∩ Power Users":
  │ 150% ├───────────────────/\──
  │      │                  /  \
  │ 120% ├────────────────/────\─
  │ 100% ├·······················
  │      │
  │      Nov 10   Nov 11  Nov 12
```

**Why:**
- Experiment B jumps to 100% (Phase 4)
- Experiment C continues at 30%
- Experiment E at 10%
- Total: 140%

**What to do:**
- Reduce Experiment B Phase 4 allocation
- Or adjust dates to avoid overlap

### Example 2: The Safe Period (Nov 1)

```
What you'll see on "Roku":
  │ 100% ├·······················
  │      │
  │  80% ├───────────────────────
  │      │
  │  40% ├───────────────────────
  │      │     ← Safe zone
  │  20% ├───────────────────────
  │      │
  │      Nov 1
```

**Why:**
- Only Experiment A (10%) and C (30%)
- Total: 40% - well below threshold
- No conflicts

---

## 📸 What to Screenshot for Reports

### For Management
- Full chart showing the conflict
- Conflict panel with details
- Summary panel with total conflict count

### For Engineering
- Chart with only conflicting experiments selected
- Specific segment that has the issue
- Exact dates from conflict panel

### For Documentation
- Chart showing before/after fix
- No conflicts (green) panel
- Comparison of different segments

---

*This visual guide helps you understand and interpret the Experiment Allocation Visualizer interface.*

