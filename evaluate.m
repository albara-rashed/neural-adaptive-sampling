function [mae,rmse,iae] = evaluate(signal, seconds)
% Score a schedule against a 1 Hz reference using last-value hold.
% Example: evaluate(1:3600, floor((0:323)*3600/324))
signal = signal(:);
seconds = seconds(:);
assert(all(isfinite(signal)) && seconds(1)==0 && all(diff(seconds)>0));
assert(all(seconds==floor(seconds)) && seconds(end)<numel(signal));
held = repelem(signal(seconds+1),diff([seconds;numel(signal)]));
err = signal-held;
mae = mean(abs(err));
rmse = sqrt(mean(err.^2));
iae = sum(abs(err));
end
