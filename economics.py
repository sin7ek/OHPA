"""Gross tariff-equivalent costs, never actual grid attribution.
Inputs are event-aligned W, EUR/kWh and seconds. No extrapolation.
"""
import numpy as np

def summarize(duration, price, electrical, thermal, buh, defrost):
    d=np.asarray(duration,dtype=float); p=np.asarray(price,dtype=float)
    e=np.asarray(electrical,dtype=float); q=np.asarray(thermal,dtype=float)
    b=np.asarray(buh,dtype=float); de=np.asarray(defrost,dtype=float)
    if any(v.shape!=d.shape for v in (p,e,q,b,de)) or np.any(~np.isfinite(d)) or np.any(d<=0):
        raise ValueError("Invalid aligned tariff inputs")
    total=float(d.sum())
    known=np.isfinite(p); metered=np.isfinite(e)&(e>=0)
    joint=known&metered
    thermal_joint=joint&np.isfinite(q)
    def energy(v,mask):
        return float(np.sum(v[mask]*d[mask])/3.6e6) if mask.any() else None
    def cost(v,mask):
        return float(np.sum(v[mask]*p[mask]*d[mask])/3.6e6) if mask.any() else None
    def ratio(a,b):return a/b if a is not None and b is not None and b>0 else None
    gross=cost(e,joint); priced=energy(e,joint); measured=energy(e,metered)
    matched_heat=energy(q,thermal_joint); matched_cost=cost(e,thermal_joint)
    defrost_joint=joint&(de==1)
    buh_joint=known&np.isfinite(b)&(b>=0)
    def pct(mask):return 100*float(d[mask].sum())/total if total else 0
    return dict(gross_cost_eur=gross,priced_electrical_kwh=priced,
        price_coverage_pct=pct(known),cost_coverage_pct=pct(joint),
        cost_energy_coverage_pct=ratio(100*priced if priced is not None else None,measured),
        weighted_price_eur_kwh=ratio(gross,priced),
        thermal_cost_eur_kwh=ratio(matched_cost,matched_heat),
        cost_thermal_coverage_pct=pct(thermal_joint),
        priced_net_heat_kwh=matched_heat,
        buh_cost_eur=cost(b,buh_joint),buh_cost_coverage_pct=pct(buh_joint),
        defrost_cost_eur=cost(e,defrost_joint),
        defrost_cost_coverage_pct=100*float(d[defrost_joint].sum())/float(d[de==1].sum()) if (de==1).any() else None)
