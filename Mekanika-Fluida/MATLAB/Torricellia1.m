clear;
clc;
close all;

% Import data Python
data = readtable('../percobaana1.csv');

% Extract simulation data
t = data{:,1};
h_num = data{:,2};
h_ana = data{:,3};
v = data{:,4};
Q = data{:,5};

% Plot water height
figure('Color','w');

plot(t,h_num*100,'b-','LineWidth',2);
hold on;
plot(t,h_ana*100,'r--','LineWidth',1.5);

xlabel('Time (s)');
ylabel('Water Height (cm)');
title('Torricelli Water Height - Test A1');

legend('Python Numerical','Analytical');
grid on;
box on;

% Calculate RMSE
RMSE = sqrt(mean((h_num-h_ana).^2))*100;

fprintf('RMSE A1 = %.6f cm\n',RMSE);