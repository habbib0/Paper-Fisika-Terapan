
# ==========================================
# TORRICELLI FLUID MECHANICS LABORATORY
# Scientific Graph Generation
# ==========================================

reset

cd "C:/Users/RYZEN/Documents/Mekflu"

set datafile separator ","
set datafile columnheaders

set terminal pngcairo size 2400,1600 enhanced font "Times New Roman,24"

set border linewidth 1.5
set grid
set key top right
set tics out
set xlabel "Time (s)"
set xrange [0:*]
set yrange [0:*]

# Line styles

set style line 1 lc rgb "#0072B2" lw 4 dt 1
set style line 2 lc rgb "#D55E00" lw 4 dt 2
set style line 3 lc rgb "#009E73" lw 4 dt 3
set style line 4 lc rgb "#CC79A7" lw 4 dt 4

# ==========================================
# EXPERIMENT A: ORIFICE DIAMETER
# ==========================================

set output "figures/A1_Height.png"
set title "Effect of Orifice Diameter on Water Height"
set ylabel "Water Height (cm)"

plot "percobaana1.csv" using 1:($2*100) with lines ls 1 title "d = 3 mm", \
     "percobaana2.csv" using 1:($2*100) with lines ls 2 title "d = 5 mm", \
     "percobaana3.csv" using 1:($2*100) with lines ls 3 title "d = 8 mm", \
     "percobaana4.csv" using 1:($2*100) with lines ls 4 title "d = 10 mm"

set output "figures/A2_Velocity.png"
set title "Effect of Orifice Diameter on Flow Velocity"
set ylabel "Ideal Flow Velocity (m/s)"

plot "percobaana1.csv" using 1:4 with lines ls 1 title "d = 3 mm", \
     "percobaana2.csv" using 1:4 with lines ls 2 title "d = 5 mm", \
     "percobaana3.csv" using 1:4 with lines ls 3 title "d = 8 mm", \
     "percobaana4.csv" using 1:4 with lines ls 4 title "d = 10 mm"

set output "figures/A3_Discharge.png"
set title "Effect of Orifice Diameter on Water Discharge"
set ylabel "Discharge (mL/s)"

plot "percobaana1.csv" using 1:($5*1e6) with lines ls 1 title "d = 3 mm", \
     "percobaana2.csv" using 1:($5*1e6) with lines ls 2 title "d = 5 mm", \
     "percobaana3.csv" using 1:($5*1e6) with lines ls 3 title "d = 8 mm", \
     "percobaana4.csv" using 1:($5*1e6) with lines ls 4 title "d = 10 mm"

# ==========================================
# EXPERIMENT B: INITIAL WATER HEIGHT
# ==========================================

set output "figures/B1_Height.png"
set title "Effect of Initial Water Height on Drainage"
set ylabel "Water Height (cm)"

plot "percobaanb1.csv" using 1:($2*100) with lines ls 1 title "h0 = 10 cm", \
     "percobaanb2.csv" using 1:($2*100) with lines ls 2 title "h0 = 20 cm", \
     "percobaanb3.csv" using 1:($2*100) with lines ls 3 title "h0 = 30 cm", \
     "percobaanb4.csv" using 1:($2*100) with lines ls 4 title "h0 = 40 cm"

set output "figures/B2_Velocity.png"
set title "Effect of Initial Water Height on Flow Velocity"
set ylabel "Ideal Flow Velocity (m/s)"

plot "percobaanb1.csv" using 1:4 with lines ls 1 title "h0 = 10 cm", \
     "percobaanb2.csv" using 1:4 with lines ls 2 title "h0 = 20 cm", \
     "percobaanb3.csv" using 1:4 with lines ls 3 title "h0 = 30 cm", \
     "percobaanb4.csv" using 1:4 with lines ls 4 title "h0 = 40 cm"

set output "figures/B3_Discharge.png"
set title "Effect of Initial Water Height on Water Discharge"
set ylabel "Discharge (mL/s)"

plot "percobaanb1.csv" using 1:($5*1e6) with lines ls 1 title "h0 = 10 cm", \
     "percobaanb2.csv" using 1:($5*1e6) with lines ls 2 title "h0 = 20 cm", \
     "percobaanb3.csv" using 1:($5*1e6) with lines ls 3 title "h0 = 30 cm", \
     "percobaanb4.csv" using 1:($5*1e6) with lines ls 4 title "h0 = 40 cm"

# ==========================================
# EXPERIMENT C: DISCHARGE COEFFICIENT
# ==========================================

set output "figures/C1_Height.png"
set title "Effect of Discharge Coefficient on Water Height"
set ylabel "Water Height (cm)"

plot "percobaanc1.csv" using 1:($2*100) with lines ls 1 title "Cd = 0.60", \
     "percobaanc2.csv" using 1:($2*100) with lines ls 2 title "Cd = 0.70", \
     "percobaanc3.csv" using 1:($2*100) with lines ls 3 title "Cd = 0.80", \
     "percobaanc4.csv" using 1:($2*100) with lines ls 4 title "Cd = 1.00"

set output "figures/C2_Velocity.png"
set title "Effect of Discharge Coefficient on Flow Velocity"
set ylabel "Ideal Flow Velocity (m/s)"

plot "percobaanc1.csv" using 1:4 with lines ls 1 title "Cd = 0.60", \
     "percobaanc2.csv" using 1:4 with lines ls 2 title "Cd = 0.70", \
     "percobaanc3.csv" using 1:4 with lines ls 3 title "Cd = 0.80", \
     "percobaanc4.csv" using 1:4 with lines ls 4 title "Cd = 1.00"

set output "figures/C3_Discharge.png"
set title "Effect of Discharge Coefficient on Water Discharge"
set ylabel "Discharge (mL/s)"

plot "percobaanc1.csv" using 1:($5*1e6) with lines ls 1 title "Cd = 0.60", \
     "percobaanc2.csv" using 1:($5*1e6) with lines ls 2 title "Cd = 0.70", \
     "percobaanc3.csv" using 1:($5*1e6) with lines ls 3 title "Cd = 0.80", \
     "percobaanc4.csv" using 1:($5*1e6) with lines ls 4 title "Cd = 1.00"

# ==========================================
# ANALYTICAL VS EULER VALIDATION
# Baseline: A2
# ==========================================

set output "figures/Validation.png"
set title "Analytical Solution vs Euler Method"
set ylabel "Water Height (cm)"

plot "percobaana2.csv" using 1:($2*100) with lines ls 1 title "Analytical Solution", \
     "percobaana2.csv" using 1:($3*100) with lines ls 2 title "Euler Method"

# ==========================================
# RMSE ANALYSIS
# ==========================================

array RMSE[12]

groups = "a b c"

do for [j=1:3] {
    do for [i=1:4] {
        filename = sprintf("percobaan%s%d.csv", word(groups,j), i)
        stats filename using ((($2-$3)*100)**2) nooutput
        RMSE[(j-1)*4+i] = sqrt(STATS_mean)
    }
}

set print $RMSE_DATA
do for [i=1:12] {
    print i, RMSE[i]
}
set print

set datafile separator whitespace

set output "figures/RMSE.png"
set title "Root Mean Square Error of Water Height"
set xlabel "Simulation Test"
set ylabel "RMSE (cm)"
set xrange [0.5:12.5]
set yrange [0:*]
set xtics ("A1" 1, "A2" 2, "A3" 3, "A4" 4, "B1" 5, "B2" 6, "B3" 7, "B4" 8, "C1" 9, "C2" 10, "C3" 11, "C4" 12)

set boxwidth 0.65
set style fill solid 0.85 border -1
unset key

plot $RMSE_DATA using 1:2 with boxes lc rgb "#0072B2"

unset output

set terminal windows

print "======================================"
print "GRAPH GENERATION COMPLETED"
print "Check the figures folder."
print "======================================"
set datafile separator whitespace
unset datafile columnheaders
