from pathlib import Path
import json, pandas as pd, numpy as np, matplotlib.pyplot as plt
from chartstyle import use_style, SERIES, SEQ
use_style(); P=Path.cwd(); O=P/'outputs'/'next-steps'; x=P/'coffeeOrdersData.xlsx'
orders=pd.read_excel(x,sheet_name='orders',engine='openpyxl')
customers=pd.read_excel(x,sheet_name='customers',engine='openpyxl')
products=pd.read_excel(x,sheet_name='products',engine='openpyxl')
assert customers['Customer ID'].is_unique and products['Product ID'].is_unique
base=orders[['Order ID','Order Date','Customer ID','Product ID','Quantity']].copy()
df=base.merge(customers[['Customer ID','Customer Name','Country','Loyalty Card']],on='Customer ID',how='left',validate='many_to_one').merge(products,on='Product ID',how='left',validate='many_to_one')
assert len(df)==len(orders)
unmatched={'customers':int(df['Customer Name'].isna().sum()),'products':int(df['Unit Price'].isna().sum())}
df['Sales_calc']=df.Quantity*df['Unit Price']; reconciliation=float(np.nanmax(np.abs(df.Sales_calc-orders.Sales)))
assert reconciliation < 0.011
df['Sales']=df.Sales_calc; df['Order Date']=pd.to_datetime(df['Order Date']); df['month']=df['Order Date'].dt.to_period('M').dt.to_timestamp()
monthly=df.groupby('month').Sales.sum(); roll=monthly.rolling(3).mean(); country=df.groupby('Country').agg(revenue=('Sales','sum'),orders=('Order ID','nunique')); country['aov']=country.revenue/country.orders; country['share']=country.revenue/df.Sales.sum()
cust=df.groupby(['Customer ID','Customer Name']).agg(revenue=('Sales','sum'),orders=('Order ID','nunique')).sort_values('revenue',ascending=False); cust['aov']=cust.revenue/cust.orders
loyal=df.groupby('Loyalty Card').agg(revenue=('Sales','sum'),orders=('Order ID','nunique'),customers=('Customer ID','nunique')); loyal['aov']=loyal.revenue/loyal.orders; loyal['orders_per_customer']=loyal.orders/loyal.customers
rs=df.pivot_table(index='Roast Type',columns='Size',values='Sales',aggfunc='sum',fill_value=0)
summary={'source_rows':len(orders),'total_revenue':float(df.Sales.sum()),'orders':int(df['Order ID'].nunique()),'order_lines':len(df),'customers':int(df['Customer ID'].nunique()),'products':int(df['Product ID'].nunique()),'countries':int(df.Country.nunique()),'date_start':str(df['Order Date'].min().date()),'date_end':str(df['Order Date'].max().date()),'average_order_value':float(df.Sales.sum()/df['Order ID'].nunique()),'revenue_per_customer':float(df.Sales.sum()/df['Customer ID'].nunique()),'best_month':str(monthly.idxmax().date()),'best_month_revenue':float(monthly.max()),'worst_month':str(monthly.idxmin().date()),'worst_month_revenue':float(monthly.min()),'top_country':country.revenue.idxmax(),'top_country_revenue':float(country.revenue.max()),'top_country_share':float(country.share.max()),'top5_share':float(cust.head(5).revenue.sum()/df.Sales.sum()),'top10_share':float(cust.head(10).revenue.sum()/df.Sales.sum()),'unmatched':unmatched,'sales_reconciliation_max_abs':reconciliation,'loyalty':loyal.reset_index().to_dict('records')}
(O/'coffee_sales_summary.json').write_text(json.dumps(summary,indent=2)); monthly.rename('revenue').to_csv(O/'coffee_revenue_monthly.csv'); country.to_csv(O/'coffee_country_summary.csv'); cust.head(10).to_csv(O/'coffee_top_customers.csv'); loyal.to_csv(O/'coffee_loyalty_summary.csv'); rs.to_csv(O/'coffee_roast_size.csv')
fig,ax=plt.subplots(); ax.plot(monthly.index,monthly,color=SERIES[0],label='Monthly revenue'); ax.plot(roll.index,roll,color=SERIES[1],label='3-month mean'); ax.set(xlabel='Month',ylabel='Revenue (workbook currency)',title=f"Revenue peaked at {monthly.max():,.0f} in {monthly.idxmax():%b %Y}"); ax.legend(); fig.savefig(O/'coffee_revenue_over_time.png'); plt.close(fig)
fig,ax=plt.subplots(); c=country.sort_values('revenue'); ax.barh(c.index,c.revenue,color=SERIES[0]); ax.set(xlabel='Revenue (workbook currency)',ylabel='Country',title=f"{country.revenue.idxmax()} generated {country.share.max():.1%} of revenue"); fig.savefig(O/'coffee_revenue_by_country.png'); plt.close(fig)
fig,ax=plt.subplots(); c=cust.head(5).sort_values('revenue'); ax.barh(c.index.get_level_values(1),c.revenue,color=SERIES[0]); ax.set(xlabel='Revenue (workbook currency)',ylabel='Customer',title=f"The top five customers generated {summary['top5_share']:.1%} of revenue"); fig.savefig(O/'coffee_top5_customers.png'); plt.close(fig)
fig,ax=plt.subplots(); rs.plot.barh(ax=ax,color=SEQ[:len(rs.columns)]); ax.set(xlabel='Revenue (workbook currency)',ylabel='Roast type',title='Roast and pack-size revenue reveal the product mix'); ax.legend(title='Pack size'); fig.savefig(O/'coffee_roast_size_revenue.png'); plt.close(fig)
fig,axs=plt.subplots(1,2,sharey=False); loyal.aov.plot.bar(ax=axs[0],color=SERIES[:2]); loyal.orders_per_customer.plot.bar(ax=axs[1],color=SERIES[:2]); axs[0].set(title='Average order value',ylabel='Workbook currency'); axs[1].set(title='Orders per customer',ylabel='Orders'); fig.suptitle('Loyalty differences are observational, not causal'); fig.tight_layout(); fig.savefig(O/'coffee_loyalty_comparison.png'); plt.close(fig)
print(pd.DataFrame([summary]).T.rename(columns={0:'value'})); print('\nLoyalty\n',loyal); print('\nTop five\n',cust.head())
