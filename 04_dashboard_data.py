import pandas as pd, json
o=pd.read_csv('orders_clean.csv',parse_dates=['created_at_ist']); o=o[o.status=='DELIVERED'].copy()
c=json.load(open('data/cost_sheet.json'))
rider=pd.read_csv('data/cost_rider_by_hour.csv').set_index('hour').rider_cost_per_order
h=o.created_at_ist.dt.hour; date=o.created_at_ist.dt.normalize()
live=(h<4)&(date>='2026-09-28')
o['store_cost']=0.0
o.loc[live,'store_cost']=c['night_store_cost_per_store_per_night_inr']/o[live].groupby([o.store_id,date]).store_id.transform('size')
o['margin']=(c['gross_margin_on_goods']*(o.gmv-o.discount)+o.delivery_fee-o.refund_amount-h.map(rider)-c['packaging_cost_per_order']-o.store_cost).round(2)
o['band']=pd.cut(h,[-1,3,11,16,23],labels=['Night 00-04','Morning 04-12','Afternoon 12-17','Evening 17-24'])
o['week']=(date-pd.to_timedelta(o.created_at_ist.dt.weekday,unit='D')).dt.date
o['on_time']=(o.delivered_minutes<=o.promised_minutes).astype(int)
a=pd.read_csv('data/experiment_assignment.csv').set_index('customer_id').experiment_group
o['group']=o.customer_id.map(a).fillna('unassigned')
o[['order_id','customer_id','store_id','city','band','week','group','gmv','margin','on_time']].to_csv('dash/dashboard_data.csv.gz',index=False)
