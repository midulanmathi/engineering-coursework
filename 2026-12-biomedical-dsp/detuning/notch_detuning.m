% Self-contained notch-detuning experiment; uses generated signals only.
% Compare a broad linear-phase FIR bandstop with a narrow IIR notch.
set(groot,'defaultFigureVisible','off');
Fs = 500;
N = 320;
bFIR = fir1(N,[56 64]/(Fs/2),'stop');
w0 = 2*pi*60/Fs;
r = 0.97;
bIIR = [1 -2*cos(w0) 1];
aIIR = [1 -2*r*cos(w0) r*r];
bIIR = bIIR * sum(aIIR)/sum(bIIR); % unity DC gain
assert(max(abs(roots(aIIR))) < 1,'IIR notch must be stable');

% Sweep a drifting sinusoid around the nominal 60 Hz interference.
driftHz = (-8:0.05:8)';
fInterference = 60 + driftHz;
HFIR = freqz(bFIR,1,fInterference,Fs);
HIIR = freqz(bIIR,aIIR,fInterference,Fs);
firDb = 20*log10(max(abs(HFIR),1e-12));
iirDb = 20*log10(max(abs(HIIR),1e-12));

% Verify the response prediction against actual causal filtering at three
% representative offsets. Estimate the interference tone after startup.
probeDrift = [-2 0 2];
probeDbFIR = zeros(size(probeDrift));
probeDbIIR = zeros(size(probeDrift));
t = (0:(12*Fs-1))'/Fs;
steady = t >= 6 & t < 11;
for k = 1:numel(probeDrift)
    f = 60 + probeDrift(k);
    x = sin(2*pi*10*t) + 0.5*sin(2*pi*f*t);
    yFIR = filter(bFIR,1,x);
    yIIR = filter(bIIR,aIIR,x);
    toneAmp = @(y) abs((2/nnz(steady))*sum(y(steady).*exp(-2i*pi*f*t(steady))));
    inAmp = toneAmp(x);
    probeDbFIR(k) = 20*log10(toneAmp(yFIR)/inAmp);
    probeDbIIR(k) = 20*log10(toneAmp(yIIR)/inAmp);
    expectedFIR = interp1(fInterference,firDb,f);
    expectedIIR = interp1(fInterference,iirDb,f);
    assert(abs(probeDbFIR(k)-expectedFIR) < 0.15,'FIR time/response mismatch');
    if expectedIIR > -100
        assert(abs(probeDbIIR(k)-expectedIIR) < 0.15,'IIR time/response mismatch');
    else
        assert(probeDbIIR(k) < -100,'Nominal IIR notch should suppress the tone below -100 dB');
    end
end
idx2 = find(probeDrift == 2,1);
assert(probeDbFIR(idx2) < probeDbIIR(idx2)-10, ...
    'FIR should reject +2 Hz drift more than the narrow IIR notch');

% Delay comparison at the preserved 10 Hz component. FIR delay is exact;
% estimate IIR group delay from the local phase slope around 10 Hz.
phaseStepHz = 0.01;
Hphase = freqz(bIIR,aIIR,[10-phaseStepHz 10+phaseStepHz],Fs);
Hminus = Hphase(1);
Hplus = Hphase(2);
iirDelayMs = -angle(Hplus*conj(Hminus))/(2*pi*(2*phaseStepHz))*1000;
firDelayMs = 1000*N/(2*Fs);

fprintf('Drift +2 Hz (62 Hz tone): FIR %.2f dB, IIR %.2f dB\n', ...
    probeDbFIR(idx2),probeDbIIR(idx2));
fprintf('Nominal 60 Hz: FIR %.2f dB, IIR %.2f dB\n', ...
    probeDbFIR(2),probeDbIIR(2));
fprintf('Delay at 10 Hz: FIR %.1f ms, IIR %.2f ms (local group delay)\n', ...
    firDelayMs,iirDelayMs);

fig = figure('Color','w','Position',[100 100 900 560]);
plot(driftHz,firDb,'LineWidth',1.5); hold on;
plot(driftHz,iirDb,'LineWidth',1.5);
yline(-3,'k:','-3 dB');
plot(probeDrift,probeDbFIR,'o','HandleVisibility','off');
plot(probeDrift,probeDbIIR,'s','HandleVisibility','off');
grid on; xlim([-8 8]); ylim([-100 5]);
xlabel('Interference drift from 60 Hz (Hz)');
ylabel('Gain at drifting tone (dB)');
legend('FIR bandstop: 56–64 Hz','IIR notch: pole radius 0.97','Location','south');
title('Notch detuning: rejection versus frequency drift');
exportgraphics(fig,fullfile(fileparts(mfilename('fullpath')),'notch_detuning.png'),'Resolution',150);
close(fig);
fprintf('PASS: stable IIR, time-domain checks match responses, and FIR is more drift-tolerant.\n');
