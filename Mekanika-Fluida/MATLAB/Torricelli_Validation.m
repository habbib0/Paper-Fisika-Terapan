clear;
clc;
close all;

%% PARAMETER SIMULASI

g = 9.81;
D = 0.20;
A = pi*D^2/4;
N = 2001;

tests = {'A1','A2','A3','A4', ...
         'B1','B2','B3','B4', ...
         'C1','C2','C3','C4'};

% Diameter lubang (m)
d = [3 5 8 10 5 5 5 5 5 5 5 5]/1000;

% Tinggi awal air (m)
h0 = [30 30 30 30 10 20 30 40 30 30 30 30]/100;

% Koefisien debit
Cd = [0.8 0.8 0.8 0.8 ...
      0.8 0.8 0.8 0.8 ...
      0.6 0.7 0.8 1.0];

%% PENYIMPANAN HASIL

RMSE_Python = zeros(12,1);
RMSE_MATLAB = zeros(12,1);
RMSE_Comparison = zeros(12,1);
DrainTime = zeros(12,1);

%% VALIDASI 12 PERCOBAAN

figure('Color','w','Name','Torricelli Validation');

tiledlayout(3,4);

for j = 1:12

    % Perhitungan parameter fisika
    a = pi*d(j)^2/4;
    k = Cd(j)*a*sqrt(2*g)/A;
    T = 2*sqrt(h0(j))/k;

    DrainTime(j) = T;

    t = linspace(0,T,N)';
    dt = t(2)-t(1);

    % Solusi analitis independen
    h_ana = max(sqrt(h0(j))-k*t/2,0).^2;

    % Solusi numerik MATLAB (Euler)
    h_mat = zeros(N,1);
    h_mat(1) = h0(j);

    for i = 2:N
        h_mat(i) = max(h_mat(i-1) ...
            - k*sqrt(h_mat(i-1))*dt,0);
    end

    % Membaca hasil Python
    filename = fullfile('..', ...
        ['percobaan' lower(tests{j}) '.csv']);

    data = readtable(filename);

    t_py = data.Time_s;
    h_py = data.Height_Euler_m;

    % Memastikan waktu pembanding sama
    assert(numel(t_py)==N && ...
        max(abs(t_py-t))<1e-6, ...
        'Time mismatch: %s',tests{j});

    % RMSE dalam cm
    RMSE_Python(j) = ...
        sqrt(mean((h_py-h_ana).^2))*100;

    RMSE_MATLAB(j) = ...
        sqrt(mean((h_mat-h_ana).^2))*100;

    RMSE_Comparison(j) = ...
        sqrt(mean((h_py-h_mat).^2))*100;

    % Grafik perbandingan
    nexttile;

    plot(t_py,h_py*100,'b-', ...
        'LineWidth',1.8);
    hold on;

    plot(t,h_mat*100,'g-.', ...
        'LineWidth',1.5);

    plot(t,h_ana*100,'r--', ...
        'LineWidth',1.2);

    title(['Test ' tests{j}]);
    xlabel('Time (s)');
    ylabel('Height (cm)');
    grid on;

    if j == 1
        legend('Python','MATLAB','Analytical');
    end

end

sgtitle('Torricelli Model Validation');

%% TABEL HASIL

Results = table(tests',DrainTime, ...
    RMSE_Python,RMSE_MATLAB,RMSE_Comparison, ...
    'VariableNames',{'Test','DrainTime_s', ...
    'RMSE_Python_cm','RMSE_MATLAB_cm', ...
    'RMSE_Python_vs_MATLAB_cm'});

format long g;
disp(Results);

%% GRAFIK RMSE

figure('Color','w','Name','RMSE Comparison');

bar([RMSE_Python RMSE_MATLAB]);

xticks(1:12);
xticklabels(tests);

xlabel('Simulation Test');
ylabel('RMSE (cm)');
title('Python vs MATLAB RMSE');
legend('Python','MATLAB');
grid on;
%% EXPORT VALIDATION RESULTS

exportgraphics(figure(1), ...
    'MATLAB_Validation.png','Resolution',300);

exportgraphics(figure(2), ...
    'MATLAB_RMSE.png','Resolution',300);

writetable(Results,'MATLAB_Results.csv');

disp('MATLAB EXPORT COMPLETED');