\# Dataset Analysis: Student Performance Factors



\## Dataset Source

Kaggle - Student Performance Factors (data/StudentPerformanceFactors.csv).



\## How to Run

py analysis.py



\## Key Findings

\- Cleaning missing categorical values (Teacher\_Quality, Parental\_Education\_Level, Distance\_from\_Home) with the mode preserved all rows while documenting each column's strategy.

\- Filtering students with Hours\_Studied >= 20 and Attendance >= 85 isolates high-effort profiles, and Score\_Per\_Study\_Hour highlights top efficiency cases.

\- Grouping Exam\_Score by Teacher\_Quality and computing NumPy statistics (mean, std, max, argmax, z-score normalization) summarizes score spread across the dataset.



\## Limitation

The dataset reflects observational/self-reported school attributes and does not prove causal effects on exam outcomes without controlling for unmeasured factors.

