#!/usr/bin/env python3
"""अष्टोत्तरशततत्त्वम्: native arithmetic and independent modern validation.
Run: python -m pip install pyswisseph==2.10.3.2; python code/reproduce.py
No ephemeris is used for native arithmetic. Modern samples use Moshier explicitly.
"""
import csv, math, json
from pathlib import Path
from datetime import datetime, timedelta, timezone
from fractions import Fraction as F
from functools import reduce
from math import gcd
import swisseph as s
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/'data'; DATA.mkdir(exist_ok=True)
AU=149597870.7; DS=1391400.; DM=3474.8; Y=4320000
N={'सूर्य':4320000,'चन्द्र':57753336,'मङ्गल':2296832,'बुधशीघ्रोच्च':17937060,'गुरु':364220,'शुक्रशीघ्रोच्च':7022376,'शनि':146568}
UTC=timezone.utc; IST=timezone(timedelta(hours=5,minutes=30)); BASE=datetime(2000,1,1,12,tzinfo=UTC)
def jd(d): return 2451545.+(d-BASE).total_seconds()/86400
def stamp(j, tz=UTC): return (BASE+timedelta(seconds=round((j-2451545.)*86400))).astimezone(tz).isoformat(timespec='seconds')
def save(name,rows):
    with (DATA/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def angle(n): return math.degrees(2*math.asin(1/(2*n)))*60
def native():
    rows=[]
    def add(sys,body,D,C=None,r=None,B=None,p=math.pi,kind='circular',note=''):
        if r is None: r=C/(2*p) if C is not None else None
        q=r/D if r is not None else 10800/(math.pi*B)
        rows.append(dict(system=sys,body=body,method=kind,diameter_yojana=D,orbit_yojana=C,radial_distance_yojana=r,mean_arcmin=B,ratio=q,percent_from_108=100*(q/108-1),orbit_to_body_circumference=2*q,required_radius_yojana=108*D if D else None,required_orbit_yojana=216*p*D if D else None,required_diameter_yojana=r/108 if r is not None else None,required_arcmin=180*60/(math.pi*108) if B is not None else None,note=note))
    for b,D,C in [('Sun',6500,4331500),('Moon',480,324000)]:
        add('Surya Siddhanta',b,D,C);add('Surya Siddhanta',b,D,C,p=math.sqrt(10),kind='native sqrt(10)')
        add('Surya Siddhanta',b,D,C,r=C*3438/21600,p=21600/(2*3438),kind='native linear 3438',note='same constants; rounded angular radius')
    for b,D,C in [('Sun',4410,216000*N['चन्द्र']/Y),('Moon',315,216000)]:add('Aryabhatiya',b,D,C)
    for b,D,r in [('Sun',4410,459585),('Moon',315,34377),('Sun variant',4410,455985)]:add('Mahabhaskariya',b,D,2*math.pi*r,r,kind='stated distance; circular equivalent',note='solar variant not resolved')
    for b,D,C in [('Sun',6522,324000*57753300/Y),('Moon',480,324000)]:add('Brahmasphutasiddhanta',b,D,C,note='inherited source reconstruction')
    for b,B in [('Sun',30),('Moon',34)]:add('Romaka',b,None,B=B,kind='common linear angular conversion',note='textual reading not frozen; no absolute dimensions')
    save('native_mean_geometry.csv',rows)
    orbit=[]
    for sys,C,n in [('Surya Siddhanta',324000,57753336),('Brahmasphutasiddhanta',324000,57753300),('Aryabhatiya',216000,57753336)]:
        sky=C*n*1000
        orbit.append(dict(system=sys,lunar_orbit=C,lunar_revolutions_kalpa=n*1000,solar_revolutions_kalpa=Y*1000,sky_circuit=sky,derived_solar_orbit=sky/(Y*1000),note='Arithmetic extension to 1000 yugas; only SS and inherited BSS use sky-circuit rule; Aryabhata row is equivalent arithmetic, not a quoted kalpa rule.'))
    save('orbital_reconstruction.csv',orbit)
    p=[]
    for system,Ds,Dm,pi in [('Brahmanda',9000,18000,3)]:
        for b,D in [('Sun',Ds),('Moon',Dm)]:p.append(dict(system=system,body=b,diameter=D,body_circumference=pi*D,hypothetical_r108=108*D,hypothetical_orbit_diameter=216*D,hypothetical_orbit_circumference=216*pi*D,note='counterfactual, not stated by source'))
    save('puranic_counterfactual.csv',p)
    boundaries=[0,1728000,3024000,3888000,4320000];y=[]
    for name,n in N.items():
        row={'variable':name,'revolutions':n,'quarter_revolutions':str(F(n,4)),'24000_revolutions':str(F(n,180)),'24000_whole_revolutions':n//180,'24000_residual_deg':str(F(n%180,180)*360)}
        for t in boundaries:
            row[f'anchor_krita_end_t{t}']=str((F((t-1728000)*n,Y)%1)*360);row[f'anchor_start_t{t}']=str((F(t*n,Y)%1)*360)
        y.append(row)
    save('yuga_recurrences.csv',y)
    save('lunar_apsis_node.csv',[dict(variable=k,signed_revolutions_per_yuga=n,quarter_increment_deg=str(F(n,4)%1*360),quarter_signed_residual_deg=str((1 if n>0 else -1)*(F(abs(n),4)%1)*360)) for k,n in [('चन्द्रोच्च',488203),('चन्द्रपात',-232238)]])
    assert reduce(gcd,N.values())==4 and reduce(gcd,[n-N['सूर्य'] for n in N.values()])==4
    assert reduce(gcd,[*N.values(),488203,232238])==1
    a=[]
    for count in (600,30):
        for i,offset in enumerate([0,27,0,-27,0]):a.append(dict(cycles_per_yuga=count,quarter=i,elapsed_years=Y/count*i/4,ayana_deg=offset,cumulative_path_deg=27*i,absolute_arcsec_per_year=108*3600/(Y/count)))
    save('ayana_oscillation.csv',a)
    grid=[]
    for k in range(108):
        grid.append(dict(step=k+1,index_zero_based=k,start_arcmin=k*200,end_arcmin=(k+1)*200,nakshatra_index=k//4+1,pada=k%4+1,rashi_index=k//9+1,navamsa_in_rashi=k%9+1,navamsa_sign_index=k%12+1,d9_target_index=9*k%108,d9_fixed_point=(9*k%108==k),major_common_boundary=(k%36==0)))
    save('celestial_grid.csv',grid)
    assert len({r['d9_target_index'] for r in grid})==12 and sum(r['d9_fixed_point'] for r in grid)==4
    return rows

def pos(j,b,flags=0):
    v,ret=s.calc_ut(j,b,s.FLG_MOSEPH|flags)
    assert ret&s.FLG_MOSEPH,ret
    return v

def measure(j,true=False):
    flag=s.FLG_TRUEPOS if true else 0
    a=pos(j,s.SUN,flag);b=pos(j,s.MOON,flag);rs=a[2]*AU;rm=b[2]*AU;ns=rs/DS;nm=rm/DM
    sep=math.degrees(math.acos(max(-1,min(1,math.sin(math.radians(a[1]))*math.sin(math.radians(b[1]))+math.cos(math.radians(a[1]))*math.cos(math.radians(b[1]))*math.cos(math.radians(a[0]-b[0]))))))
    return dict(utc=stamp(j),jd_ut=j,sun_distance_km=rs,moon_distance_km=rm,sun_ratio=ns,moon_ratio=nm,ratio_difference=ns-nm,sun_disc_arcmin=angle(ns),moon_disc_arcmin=angle(nm),angular_separation_deg=sep,mode='true' if true else 'apparent')
def root(f,a,b):
    fa=f(a);fb=f(b)
    assert fa*fb<=0,(fa,fb,a,b)
    for _ in range(48):
        c=(a+b)/2;fc=f(c)
        if b-a<1e-9:break
        if fa*fc<=0:b=c
        else:a=c;fa=fc
    return (a+b)/2

def crossings(rows,field,target,fun):
    out=[]
    for a,b in zip(rows,rows[1:]):
        if (a[field]-target)*(b[field]-target)<0:
            j=root(fun,a['jd_ut'],b['jd_ut']);out.append(measure(j))
    return out

def modern():
    j0=jd(datetime(2027,1,1,tzinfo=UTC)); j1=jd(datetime(2028,1,1,tzinfo=UTC)); rows=[measure(j0+i/24) for i in range(round((j1-j0)*24)+1)]
    save('2027_hourly.csv',rows[:-1]); eq=crossings(rows,'ratio_difference',0,lambda j:measure(j)['ratio_difference']);save('2027_equal_discs.csv',eq)
    exact=[]
    for b in ['sun','moon']:
        for row in crossings(rows,b+'_ratio',108,lambda j:measure(j)[b+'_ratio']-108):exact.append(dict(body=b,**row))
    exact.sort(key=lambda r:r['jd_ut']);save('2027_exact_108_crossings.csv',exact)
    ja=jd(datetime(2027,4,18,tzinfo=UTC)); day=[measure(ja+i/24) for i in range(25)];save('2027_april18_hourly.csv',day)
    app=root(lambda j:measure(j)['ratio_difference'],ja,ja+1);tru=root(lambda j:measure(j,True)['ratio_difference'],ja,ja+1)
    pair=[measure(app),measure(tru,True)];save('2027_april18_equality_modes.csv',pair)
    april=[r for r in rows if r['utc'].startswith('2027-04')]; summary={'backend':'Moshier','swisseph_version':s.version,'AU_km':AU,'diameters_km':[DS,DM],'samples_2027':len(rows)-1,'equal_disc_crossings':len(eq),'near108_equal_disc_crossings':sum(107.5<=r['sun_ratio']<108.5 for r in eq),'days_both_round108':len({r['utc'][:10] for r in rows[:-1] if 107.5<=r['sun_ratio']<108.5 and 107.5<=r['moon_ratio']<108.5}),'equality_shift_seconds':(tru-app)*86400}
    for label,r in [('annual',rows[:-1]),('April',april)]:
        for b in ['sun','moon']:
            for fn in [min,max]:
                item=fn(r,key=lambda x:x[b+'_ratio']);summary[f'{label}_{b}_{fn.__name__}']={'ratio':item[b+'_ratio'],'utc':item['utc']}
    s.set_sid_mode(s.SIDM_LAHIRI)
    def lon(j):return pos(j,s.MOON,s.FLG_SIDEREAL)[0]
    start=jd(datetime(2026,11,21,tzinfo=UTC));end=start+31
    def phase(j,t):return (lon(j)-t+180)%360-180
    times=[];a=start
    for k in range(109):
        target=(k*360/108)%360;b=a+1/24
        while not (phase(a,target)<=0<=phase(b,target)):
            a=b;b+=1/24
            assert b<end
        t=root(lambda j:phase(j,target),a,b);times.append(t);a=t+1e-6
    lunar=[]
    for k,(a,b) in enumerate(zip(times,times[1:])):lunar.append(dict(step=k+1,nakshatra_index=k//4+1,pada=k%4+1,entry_utc=stamp(a),exit_utc=stamp(b),entry_ist=stamp(a,IST),exit_ist=stamp(b,IST),entry_jd_ut=a,exit_jd_ut=b,duration_hours=(b-a)*24,longitude_start_deg=k*360/108,longitude_end_deg=(k+1)*360/108))
    save('2026_lunar_pada_transits.csv',lunar)
    summary.update(lunar_start_ist=stamp(times[0],IST),lunar_end_ist=stamp(times[-1],IST),lunar_duration_days=times[-1]-times[0],lunar_min_hours=min(x['duration_hours'] for x in lunar),lunar_max_hours=max(x['duration_hours'] for x in lunar),lunar_average_hours=(times[-1]-times[0])*24/108)
    (DATA/'validation_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    return summary
if __name__=='__main__':
    native();print(json.dumps(modern(),indent=2,ensure_ascii=False))
