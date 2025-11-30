# Population-Aware Allocation Analysis

## Overview

The visualizer now incorporates population data to provide more nuanced insights into experiment allocation conflicts, helping you understand not just *if* there's a conflict, but *how many users* are actually affected.

---

## 📊 What's New

### 1. Population Percentages in Segment Dropdown

Segments now show their population size:

```
All Segments (Baseline)
Roku (30.0% of users)
iOS (30.0% of users)
Power Users (20.0% of users)
⚠️ Roku ∩ Power Users (6.0% of users)
```

**Why this matters:** You can now see at a glance how many users are in each segment, helping you prioritize which conflicts to fix first.

### 2. Population Impact Analysis Panel

A new blue panel appears below the chart showing:
- **Segment population size** (as % of total users)
- **Which experiments affect this segment**
- **Why each experiment applies** (via targeting criteria)
- **Explanation of overlap** logic

### 3. Enhanced Summary Information

The yellow summary box now includes population context:

```
Analyzing 5 experiment(s) across segment: Roku ∩ Power Users (6.0% of total population)
```

---

## 🧮 Population Calculations

### How Population Percentages Work

Based on the population CSV file:

| Segment | Parent | Percent of Parent | Percent of All Users |
|---------|--------|-------------------|---------------------|
| All | - | 100% | 100% |
| Roku | All | 30% | 30% |
| Roku - Power Users | Roku | 20% | 6% (20% of 30%) |
| iOS | All | 30% | 30% |
| Power Users | All | 20% | 20% |

### Hierarchical Calculation

For compound segments, we multiply through the hierarchy:

```
Roku Power Users = 20% of Roku × 30% of All = 6% of total users
```

---

## 💡 Key Insights This Enables

### Insight 1: Understand Overlap Impact

**Scenario:**
- Experiment A targets "Roku" at 50%
- Experiment B targets "Roku - Power Users" at 60%
- Experiment C targets "All" at 30%

**Without population data:**
- "There's a 140% conflict on Roku Power Users"

**With population data:**
- "6% of your total users (Roku Power Users) experience 140% allocation"
- "The other 24% of Roku users only experience 80% allocation (A + C)"
- "The remaining 70% of users only experience 30% allocation (C only)"

**Decision:** You might fix the Roku Power Users conflict differently if you know it only affects 6% vs 50% of users.

### Insight 2: Prioritize Conflict Resolution

**Example conflicts:**

| Segment | Allocation | Users Affected |
|---------|------------|----------------|
| Roku ∩ Power Users | 150% | 6% of users |
| iOS | 110% | 30% of users |

**Prioritization:** The iOS conflict affects 5x more users, so you might fix it first even though the Roku Power Users conflict is more severe (150% vs 110%).

### Insight 3: Understand Targeting Reach

The Population Impact panel shows which experiments affect each segment:

**Viewing "Roku ∩ Power Users" shows:**
- ✅ Experiment A (targets "Roku" - includes Roku Power Users)
- ✅ Experiment B (targets "Roku - Power Users" - direct match)
- ✅ Experiment C (targets "All" - includes everyone)

**This helps you understand:**
- Why certain experiments appear in the allocation calculation
- Which broader experiments might be creating unexpected conflicts
- How to adjust targeting to avoid conflicts

---

## 🎯 Practical Use Cases

### Use Case 1: Budget Allocation

If your experiment budget is limited:
- Focus on experiments affecting larger user populations
- Or focus on high-value segments even if smaller

**Example:**
- Roku Power Users might be 6% of users but 20% of revenue
- Population data helps you balance reach vs. value

### Use Case 2: Risk Assessment

Understanding population size helps assess risk:

**Low Risk:**
- 150% conflict affecting 1% of users
- Can potentially launch and monitor

**High Risk:**
- 110% conflict affecting 40% of users
- Must fix before launch

### Use Case 3: Incremental Rollout Planning

Population data helps plan phase increases:

**Experiment on Roku (30% of users):**
- Phase 1: 10% allocation = 3% of total users see it
- Phase 2: 50% allocation = 15% of total users see it
- Phase 3: 100% allocation = 30% of total users see it

---

## 📋 Population Data Format

The visualizer uses this structure (from your CSV):

```csv
Population,Segment,Percent of Population
All,All,100%
All,Roku,30%
Roku,Power Users,20%
All,iOS,30%
All,Power Users,20%
```

### Format Rules:

1. **Population column**: Parent segment (what this % is relative to)
2. **Segment column**: The segment name
3. **Percent of Population column**: Percentage of the parent

### Examples:

| Population | Segment | Percent | Meaning |
|------------|---------|---------|---------|
| All | Roku | 30% | Roku users are 30% of All users |
| Roku | Power Users | 20% | Power Users are 20% of Roku users |

---

## 🔍 How the Visualization Uses This Data

### Segment Dropdown

Population percentages appear after each segment name:

```
⚠️ Roku ∩ Power Users (6.0% of users)
```

This helps you quickly assess:
- Which segments are largest
- Which conflicts affect the most users
- Where to focus your attention

### Impact Analysis Panel

Shows which experiments affect the selected segment and why:

```
📊 Population Impact Analysis

Roku ∩ Power Users represents 6.0% of total users.

Experiments affecting these users:
  - Experiment A targeting: Roku
  - Experiment B targeting: Roku - Power Users
  - Experiment C targeting: All
```

This makes it crystal clear why certain experiments appear in the allocation calculation.

### Summary Box

Provides population context for the current analysis:

```
Analyzing 5 experiment(s) across segment: Roku ∩ Power Users (6.0% of total population)
```

---

## 🎓 Understanding the Math

### Simple Segment

**Roku = 30% of All**
- If you have 1,000,000 users
- Roku = 300,000 users

### Compound Segment

**Roku Power Users = 20% of Roku**
- Roku = 300,000 users
- Roku Power Users = 20% × 300,000 = 60,000 users
- As percentage of All = 60,000 / 1,000,000 = 6%

### Allocation Impact

**Experiment A: Roku at 50% allocation**
- Affects 300,000 users
- 50% of them see the experiment = 150,000 users
- As percentage of All = 150,000 / 1,000,000 = 15% of total users exposed

**Experiment B: Roku Power Users at 60% allocation**
- Affects 60,000 users
- 60% of them see the experiment = 36,000 users
- As percentage of All = 36,000 / 1,000,000 = 3.6% of total users exposed

**For Roku Power Users specifically:**
- They can be in both Experiment A and B
- If both running: potential 110% allocation (50% + 60%)
- Even though only 6% of users affected, it's still a conflict for those users

---

## ✅ Benefits

1. **Better Decision Making**
   - Understand true impact of conflicts
   - Prioritize fixes based on user reach
   - Balance reach vs. precision targeting

2. **Clearer Communication**
   - Explain conflicts to stakeholders with context
   - Show "X% of users affected"
   - Justify prioritization decisions

3. **Strategic Planning**
   - Plan rollouts based on population sizes
   - Understand targeting overlap
   - Optimize allocation across segments

4. **Risk Assessment**
   - Evaluate severity based on user impact
   - Identify high-risk vs. low-risk conflicts
   - Make informed go/no-go decisions

---

## 🚀 Next Steps

1. **Review your data** - Check that population percentages are accurate
2. **Analyze conflicts** - Look at which conflicts affect the most users
3. **Prioritize fixes** - Start with conflicts affecting largest populations (or most valuable segments)
4. **Communicate** - Use population data to explain decisions to stakeholders

---

## 📝 Notes

- Population percentages are relative to their parent segment
- Absolute percentages (relative to "All") are calculated automatically
- All conflicts are still validated at 100% - population data is for context, not a threshold change
- Even small populations can have real conflicts that need fixing

---

*Population-aware analysis helps you make smarter decisions about experiment allocation by understanding not just IF there's a conflict, but WHO is affected and HOW MANY users.*

