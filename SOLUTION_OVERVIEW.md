# Experiment Allocation Visualizer - Solution Overview

## 🎯 Problem Statement

When running multiple experiments in Statsig with overlapping timeframes and audience segments, there's a risk of **overallocation** where the total allocation exceeds 100% for a given user segment. This creates conflicts and can invalidate experiment results.

The challenge is particularly complex when dealing with:
- **Segment intersections** (e.g., Roku ∩ Power Users ∩ US)
- **Multiple phases** with different allocation percentages
- **Hierarchical targeting** (All > Platform > Platform + Segment)

## ✅ Solution Delivered

### Core Components

1. **`allocation_visualizer.html`** - Standalone version with embedded data
2. **`visualizer_dynamic.html`** - Dynamic version that loads CSV data
3. **`serve_visualizer.py`** - Python server to serve the dynamic version
4. **`start.sh`** - Quick start script for easy launching

### Key Features Implemented

#### 1. Interactive Stacked Area Chart (Plotly.js)
- **X-axis**: Timeline showing experiment dates
- **Y-axis**: Allocation percentage (0-100%+)
- **Stacked areas**: Each experiment shown as filled area, stacking to show total
- **Top of stack**: Represents total allocation (replaces separate total line)
- **100% threshold**: Red dashed line indicating the danger zone
- **Red zone shading**: Area above 100% highlighted when conflicts occur
- **Hover details**: Detailed information on hover for each experiment

#### 2. Segment Selection & Analysis
The visualization handles complex segment logic:

```
Hierarchy:
└── All (100% of users)
    ├── Roku (Roku platform users)
    │   └── Roku ∩ Power Users
    ├── iOS (iOS platform users)
    └── Power Users (cross-platform segment)
```

**Logic Rules:**
- "All" targeting applies to every segment
- Platform targeting applies to all users on that platform
- Compound segments (e.g., "Roku - Power Users") create intersections
- The tool automatically calculates which experiments affect each segment

#### 3. Conflict Detection & Highlighting

**Visual Indicators:**
- ⚠️ **Red highlighting** in experiment selector for conflicting experiments
- **Exclamation icon** prefix on problematic experiments
- **Conflict panel** below chart with detailed breakdown
- **Color-coded status**: Red for conflicts, green for safe

**Detection Algorithm:**
```javascript
For each segment:
  For each date in range:
    Calculate total allocation = Σ(experiments applying to segment)
    If total > 100%:
      Flag as conflict
      Identify contributing experiments
```

#### 4. Multi-Phase Support

Each experiment can have multiple phases with different allocations:

```
Experiment A:
  Phase 1: Nov 1-3, 10%
  Phase 2: Nov 3-7, 50%
  Phase 3: Nov 7-10, 20%
```

The visualization shows:
- Smooth transitions between phases
- Different allocation levels over time
- Phase-specific conflict detection

## 🔍 Example Scenario Handled

### Input Data:
```
Experiment A: Roku, 50% (Nov 1-10)
Experiment B: Roku - Power Users, 60% (Nov 2-8)
Experiment C: All, 30% (Nov 1-30)
```

### Analysis for "Roku ∩ Power Users":

| Date | Exp A | Exp B | Exp C | Total | Conflict? |
|------|-------|-------|-------|-------|-----------|
| Nov 1 | 50% | 0% | 30% | 80% | ✓ No |
| Nov 2-8 | 50% | 60% | 30% | 140% | ❌ YES |
| Nov 9-10 | 50% | 0% | 30% | 80% | ✓ No |

### Visualization Output:
1. Line chart shows all three experiments + total
2. Total line exceeds 100% threshold during Nov 2-8
3. All three experiments highlighted in red (conflict contributors)
4. Conflict panel shows: "Nov 2-8: 140% allocation on Roku ∩ Power Users"

## 🛠️ Technical Implementation

### Segment Intersection Algorithm

```javascript
class SegmentAnalyzer {
  // Check if experiment target applies to query segment
  targetAppliesTo(experimentTarget, querySegment) {
    if (experimentTarget === 'All') return true;
    
    // Parse segments
    const expParts = experimentTarget.split(' - ');
    const queryParts = querySegment.split(' ∩ ');
    
    // Check if all experiment parts are in query
    return expParts.every(part => queryParts.includes(part));
  }
}
```

### Allocation Calculation

For any given segment and date:
1. Filter all experiments active on that date
2. Check if experiment target applies to segment
3. Sum allocations of applicable experiments
4. Flag if sum > 100%

### Data Flow

```
CSV File
  ↓
Parser (convert dates, parse percentages)
  ↓
SegmentAnalyzer (calculate intersections)
  ↓
Conflict Detector (identify overallocations)
  ↓
Plotly Visualization (render chart)
  ↓
User Interface (interactive controls)
```

## 📊 Usage Patterns

### Pattern 1: Initial Analysis
1. Load all experiments (default)
2. Select "All" segment to see baseline
3. Look for red warnings
4. Review conflict panel

### Pattern 2: Segment-Specific Investigation
1. Select specific segment (e.g., "Roku ∩ Power Users")
2. View which experiments contribute
3. Identify peak conflict dates
4. Adjust allocations accordingly

### Pattern 3: Experiment Comparison
1. Deselect all experiments
2. Select 2-3 specific experiments
3. See their combined impact
4. Test different combinations

## 🎨 Design Decisions

### Why Plotly?
- Interactive hover details
- Professional appearance
- Responsive design
- Easy date formatting
- Export capabilities

### Why Stacked Area Chart with Step Pattern?
- Shows allocation visually as "filled space"
- Stacking automatically shows total allocation
- Easy to see each experiment's contribution
- Intuitive representation of "taking up space"
- Conflicts immediately visible when stack exceeds threshold
- Better than separate lines for cumulative metrics
- **Step interpolation**: Accurately represents how allocations work in reality
  - Allocation stays constant during a phase
  - Changes only happen at phase boundaries
  - Creates rectangular "blocks" that are easy to read
  - No misleading diagonal transitions between discrete phases

### Why Client-Side Processing?
- No backend required for simple use
- Fast interaction
- Works offline
- Easy to deploy

### Why Python Server Option?
- Dynamic CSV loading
- File upload capability
- Professional deployment
- Easy to extend with API

## 🚀 Future Enhancements (Optional)

### Potential Additions:
1. **Layer support** - Different experiment layers
2. **Geographic targeting** - Regional segments (US, UK, etc.)
3. **Export reports** - PDF/CSV export of conflicts
4. **Recommendations** - Suggested allocation adjustments
5. **Historical analysis** - Compare past experiment schedules
6. **Calendar view** - Alternative visualization
7. **Statsig API integration** - Direct integration with Statsig
8. **Optimization algorithm** - Auto-suggest optimal allocations

## 📝 File Structure

```
Experiment Scheduler/
├── Example Statsig Scheduling Phases - Sheet1.csv  # Sample data
├── allocation_visualizer.html                      # Standalone version
├── visualizer_dynamic.html                         # Dynamic version
├── serve_visualizer.py                             # Python server
├── start.sh                                        # Quick start script
├── README.md                                       # User documentation
└── SOLUTION_OVERVIEW.md                            # This file
```

## 🎓 Key Concepts

### Allocation
The percentage of users in a segment exposed to an experiment. Must not exceed 100% total across all experiments in a layer.

### Segment
A subset of users defined by characteristics (platform, user type, location, etc.)

### Intersection (∩)
The overlap between multiple segments. Users in "Roku ∩ Power Users" must be BOTH Roku users AND Power Users.

### Phase
A time period within an experiment where allocation or other parameters may change.

### Overallocation
When the sum of allocations for a segment exceeds 100%, meaning some users would be exposed to more experiments than possible.

## 📞 Support

### Common Issues

**Q: Why isn't my experiment showing up?**
A: Check that the dates are formatted correctly and the experiment is selected in the dropdown.

**Q: Why does "All" segment show different totals than specific segments?**
A: Experiments targeting specific segments don't apply to all users, only to their target segment.

**Q: Can I use this with Statsig's layers?**
A: Currently, the tool assumes all experiments are in the same layer. For multi-layer analysis, analyze each layer separately.

**Q: How do I fix conflicts?**
A: Reduce allocation percentages, adjust timing, or use more specific targeting to separate experiments.

---

**Built for Statsig Experimentation Platform**
Version 1.0 | November 2025

