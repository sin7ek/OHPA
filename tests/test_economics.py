import numpy as np
import pytest
import core
from economics import summarize

def test_negative_and_missing_price():
    r=summarize([900,900,1800],[.2,-.1,np.nan],[2000,2000,1000],[6000,6000,3000],[500,0,500],[0,1,0])
    assert r['gross_cost_eur']==pytest.approx(.05)
    assert r['priced_electrical_kwh']==pytest.approx(1)
    assert r['cost_energy_coverage_pct']==pytest.approx(100/1.5)
    assert r['price_coverage_pct']==50
    assert r['thermal_cost_eur_kwh']==pytest.approx(.05/3)
    assert r['buh_cost_eur']==pytest.approx(.025)
    assert r['defrost_cost_eur']==pytest.approx(-.05)

def test_unknown_boundaries_and_negative_net_heat():
    r=summarize([900],[.2],[np.nan],[1000],[np.nan],[1])
    assert r['gross_cost_eur'] is None
    assert r['cost_coverage_pct']==0
    assert r['thermal_cost_eur_kwh'] is None
    r=summarize([900],[.2],[1000],[-1000],[np.nan],[1])
    assert r['thermal_cost_eur_kwh'] is None
    assert r['gross_cost_eur']==pytest.approx(.05)

def test_units():
    assert core.convert('-50','EUR/MWh','electricity_price')==-.05
    assert core.convert('25','ct/kWh','electricity_price')==.25
    assert core.convert('0.2','€/kWh','electricity_price')==.2
    assert core.convert('0.2','USD/kWh','electricity_price') is None

def test_core_tariff_integration(tmp_path,monkeypatch):
    import copy
    monkeypatch.setattr(core,'DATA',tmp_path);core.init()
    c=copy.deepcopy(core.DEFAULT);c.update(heat_only=True,buh_mode='separate',buh_thermal='inside')
    for role,value in dict(flow=1200,supply=35,**{'return':30},power=1500,buh=500,electricity_price=.2,defrost=0).items():
        m={'entity':'sensor.'+role,'attribute':'','unit':core.ROLES[role][1]}
        c['mapping'][role]=m
        events=[(0,value),(900,-.1),(1800,None)] if role=='electricity_price' else [(0,value)]
        core.add_series(core.series_id(role,m),events,0,3600)
    s=core.metrics(c,0,3600)
    assert s['gross_cost_eur']==pytest.approx(.05)
    assert s['cost_coverage_pct']==50
    assert s['system_electrical_kwh']==2
    assert s['thermal_cost_eur_kwh']==pytest.approx(.05/(6.978/2))
