% Standalone portfolio demo; generated signal, no course data or helpers.
set(groot,'defaultFigureVisible','off');
Fs = 500;
t = (0:(12*Fs-1))'/Fs;
x = sin(2*pi*10*t) + 0.5*sin(2*pi*60*t);

% A linear-phase FIR bandstop versus a narrow pole-zero notch.
N = 320;
bFIR = fir1(N,[56 64]/(Fs/2),'stop');
w0 = 2*pi*60/Fs;
r = 0.97;
bIIR = [1 -2*cos(w0) 1];
aIIR = [1 -2*r*cos(w0) r*r];
bIIR = bIIR * sum(aIIR)/sum(bIIR);  % unity gain at DC
assert(max(abs(roots(aIIR))) < 1);
assert(max(abs(bFIR-fliplr(bFIR))) < 1e-12);
yFIR = filter(bFIR,1,x);
yIIR = filter(bIIR,aIIR,x);

% An integer number of periods, after FIR and IIR startup.
steady = t >= 4 & t < 10;
amp = @(v,f) abs((2/nnz(steady))*sum(v(steady).*exp(-2i*pi*f*t(steady))));
g = @(v,f) 20*log10(amp(v,f)/amp(x,f));
f10 = [g(yFIR,10),g(yIIR,10)];
f60 = [g(yFIR,60),g(yIIR,60)];
assert(all(abs(f10) < 0.25),'10 Hz component changed too much');
assert(all(f60 < -35),'60 Hz rejection did not reach 35 dB');
fprintf('FIR: 10 Hz %+.3f dB, 60 Hz %.2f dB, causal delay %.0f ms\n',f10(1),f60(1),1000*N/(2*Fs));
fprintf('IIR: 10 Hz %+.3f dB, 60 Hz below -35 dB, largest pole radius %.3f\n',f10(2),max(abs(roots(aIIR))));

[Hf,f] = freqz(bFIR,1,8192,Fs);
Hi = freqz(bIIR,aIIR,8192,Fs);
fig = figure('Color','w','Position',[100 100 950 670]);
tiledlayout(2,1,'Padding','compact');
nexttile;
plot(f,20*log10(max(abs(Hf),1e-5)),f,20*log10(max(abs(Hi),1e-5)),'LineWidth',1.2);
xlim([0 110]); ylim([-100 5]); grid on;
ylabel('Gain (dB)'); xlabel('Frequency (Hz)'); legend('FIR','IIR','Location','southeast');
nexttile;
plot(t,x,t,yFIR,t,yIIR,'LineWidth',1.1);
xlim([4 4.5]); grid on;
ylabel('Amplitude'); xlabel('Time (s)'); legend('Input','FIR (causal)','IIR');
exportgraphics(fig,fullfile(fileparts(mfilename('fullpath')),'comparison.png'),'Resolution',140);
close(fig);
disp('PASS: stability, FIR symmetry, 10 Hz preservation and 60 Hz rejection.');
