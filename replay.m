% Regenerate Table 7 of PMC12615626 ("Water quality parameters of Chengalpattu district.")
% with MATLAB's rng(42); rand. This is the same stream as NumPy's np.random.seed(42) (replay.py).
% Runs in MATLAB and in GNU Octave (Octave loads the seed-42 Mersenne Twister state from
% mt19937_seed42_state.txt, because Octave's own seeding differs from MATLAB's).
%
% Run:  octave --no-gui --quiet replay.m

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed42_state.txt'));
else
  rng(42);
end

% --- the generating recipe ---
n = 24;
veg   = 10 + 60  * rand(n, 1);     % draws   0-23
soil  = 5  + 45  * rand(n, 1);     % draws  24-47
urban = 20 + 70  * rand(n, 1);     % draws  48-71
rand(n, 1);                        % draws  72-95: no column of Table 7
temp  = 25 + 15  * rand(n, 1);     % draws  96-119
rain  = 50 + 250 * rand(n, 1);     % draws 120-143
rand(231, 1);                      % draws 144-374: not in Table 7
n = 25;
lims = [7 9.5; 3000 7000; 600 1600; 150 500; 80 200; 1500 3000; 500 2000; 2.5 6; ...
        200 700; 20 60; 60 120; 400 1000; 2 6; 2 6; 300 900];   % pH ... Total Alkalinity
water = zeros(n, 15);
for k = 1:15
  water(:, k) = lims(k, 1) + (lims(k, 2) - lims(k, 1)) * rand(n, 1);   % draws 375-749
end

% table7.csv column order: Location, 15 water columns, Veg, Soil, Urban, Temp, Rainfall
G = [water(1:23, :), veg(1:23), soil(1:23), urban(1:23), temp(1:23), rain(1:23)];
T = dlmread('table7.csv', ',', 1, 0);
loc = T(:, 1);
P = T(:, 2:end);

% the five NITRATE cells (column 11) that are not reproduced; see README "Not explained"
expected_miss = false(size(P));
expected_miss(ismember(loc, [12 13 16 18 20]), 11) = true;

reproduced = abs(round(G * 100) / 100 - P) < 1e-9;
ok = nnz(reproduced & ~expected_miss);
n_claimed = nnz(~expected_miss);
bad = nnz(~reproduced & ~expected_miss) + nnz(reproduced & expected_miss);
for r = find(any(expected_miss, 2))'
  fprintf('Location %d, NITRATE: published %.2f, generated %.2f\n', loc(r), P(r, 11), G(r, 11));
end
fprintf('%d unexpected mismatches\n', bad);
fprintf('%d of %d Table 7 cells reproduced exactly at 2 decimals in MATLAB/Octave.\n', ok, n_claimed);
if bad > 0
  exit(1);
end
