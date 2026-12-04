# Experimental energy economics

Map an existing Home Assistant tariff entity under the optional electricity tariff role. Choose a sensor representing your full variable import tariff, including applicable taxes and supplier charges. EUR/kWh, EUR/MWh and ct/kWh are supported; negative prices are valid. Do not select a raw spot price unless already converted to the desired tariff. No tax is automatically added.

OHPA aligns Recorder state changes with electrical and net thermal measurement intervals. Gross cost = sum(power W × duration s × EUR/kWh / 3,600,000). Cost per net heat uses the same jointly observed intervals and is undefined for nonpositive net heat. BUH cost requires separate metering. Defrost cost covers observed active defrost, not recovery. Missing observations are not extrapolated. Coverage is reported separately for time and measured energy. State timestamps are not authoritative market delivery intervals; verify historical accuracy.

Not actual grid import, avoided export, battery dispatch, fixed fees or a utility bill. Explicit interval storage, fixed tariff configuration, Nord Pool/Tibber adapters and DST schedule validation remain planned in #22. No automatic heat-pump control or research sharing.
