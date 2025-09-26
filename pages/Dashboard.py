import streamlit as st
import seaborn as sns
import plotly.express as px
import pandas as pd
st.title("Welcome to Dashboard")

st.title("Explore The Insights Of  Todays Market")

pd=pd.read_csv("Global finance data .csv")

st.dataframe(pd)

st.title("Stock Market & Economic Growth")

fig=px.line(pd,x='Date',y='Index_Value',
title="Index Value Over Time",
labels={'Date':'Date','Index_Value':'Index Value'},
color='Index_Value',template='plotly_dark')
st.plotly_chart(fig)

fig=px.bar(pd,x='Country',y='Daily_Change_Percent',
title="Average Daily Change % ",
labels={'Country':'Country','Daily_Change_Percent':'Average Daily Change %'},
color='Daily_Change_Percent',template='plotly_dark')

st.plotly_chart(fig)

fig =px.bar(pd,x='Country',y='GDP_Growth_Rate_Percent',
            title="GDP Growth Rate ",
            labels={'Country':'Country','GDP_Growth_Rate_Percent':'GDP Growth Rate %'},
            color='GDP_Growth_Rate_Percent',template='plotly_dark')
st.plotly_chart(fig)

fig=px.scatter(pd,x='GDP_Growth_Rate_Percent',y='Unemployment_Rate_Percent',
               title="GDP Growth Rate vs Unemployment Rate",
               labels={'GDP_Growth_Rate_Percent':'GDP Growth Rate %','Unemployment_Rate_Percent':'Unemployment Rate %'},
               color='Country',template='plotly_dark')
st.plotly_chart(fig)

#fig=px.heatmap(pd.corr(),annot=True,fmt=".2f",cmap='coolwarm',  ##ASK
 #              title="Correlation Heatmap",
   #            )

#INFLATION,INTREST RATES AND CURRENCY

st.title("Inflation, Interest Rates, and Currency")

fig=px.line(pd,x='Date',y='Inflation_Rate_Percent',
            title="Inflation vs Intrest Rate",
            labels={'Date':'Date','Inflation_Rate_Percent':'Inflation Rate %'},
            color='Inflation_Rate_Percent',template='plotly_dark')

st.plotly_chart(fig)

fig=px.scatter(pd,x='Inflation_Rate_Percent',y='Interest_Rate_Percent',
               title="Inflation Rate vs Interest Rate",
               labels={'Inflation_Rate_Percent':'Inflation Rate %','Interest_Rate_Percent':'Interest Rate %'},
               color='Interest_Rate_Percent',template='plotly_dark')
st.plotly_chart(fig)


fig=px.line(pd,x='Date',y='Exchange_Rate_USD',
        title="Currency Exchange vs USD",
          labels={'Date':'Date','Exchange_Rate_USD':'Exchange_Rate_USD'},
            color='Exchange_Rate_USD',template='plotly_dark')



fig=px.bar(pd,x='Country',y= 'Currency_Change_YTD_Percent'
                ,title="Currency Change YTD %",
                labels={'Country':'Country','Currency_Change_YTD_Percent':'Currency Change YTD %'},
                color='Currency_Change_YTD_Percent',template='plotly_dark'
           )
st.plotly_chart(fig)


fig=px.scatter(pd,x='Exchange_Rate_USD',y='Inflation_Rate_Percent',
               title="Exchange Rate vs Inflation Rate",
               labels={'Exchangr_Rate_USD':'Exchange Rate USD','Inflation_Rate_Percent':'Inflation Rate %'},
               color='Country',template='plotly_dark')
st.plotly_chart(fig)

fig=px.bar(pd,x='Country',y='Government_Debt_GDP_Percent',
           title="Debt to GDP Ratio %",
           labels={'Country':'Country','Government_Debt_GDP_Percent':'Debt to GDP Ratio %'},
           color='Government_Debt_GDP_Percent',template='plotly_dark')

st.plotly_chart(fig)

fig=px.scatter(pd,x='Government_Debt_GDP_Percent',y='Credit_Rating',
               title="Debt to GDP Ratio % vs Credit Rating",
               labels={'Government_Debt_GDP_Percent':'Debt to GDP Ratio %','Credit_Rating':'Credit Rating'},
               color='Credit_Rating',template='plotly_dark')
st.plotly_chart(fig)

st.title("Commodities,Bonds,and Real Trade")
fig=px.line(pd,x='Date',y='Gold_Price_USD_Ounce',
           title="Gold Price Over Time",
           labels={'Date':'Date','Gold_Price_USD_Ounce':'Gold Price USD'},
           color='Gold_Price_USD_Ounce',template='plotly_dark')
st.plotly_chart(fig)

fig=px.line(pd,x='Date',y='Bond_Yield_10Y_Percent',
           title="Bond Yield Over Time",
             labels={'Date':'Date','Bond_Yield_10Y_Percent':'Bond Yield %'},
               color='Bond_Yield_10Y_Percent',template='plotly_dark'
               )
st.plotly_chart(fig)


fig=px.scatter(pd,x='Bond_Yield_10Y_Percent',y='Gold_Price_USD_Ounce',
               title="Bond Yield vs Gold Price",
               labels={'Bond_Yield_10Y_Percent':'Bond Yield %','Gold_Price_USD_Ounce':'Gold Price USD'},
               color='Gold_Price_USD_Ounce',template='plotly_dark')
st.plotly_chart(fig)


fig=px.bar(pd,x='Export_Growth_Percent',y='Import_Growth_Percent',
           title="Export vs Import Change YTD %",
            labels={'eExport_Growth_Percent':'Export Change YTD %','Import_Growth_Percent':'Import Change YTD %'},
              color='Import_Growth_Percent',template='plotly_dark'
              )
st.plotly_chart(fig)



##HOW TO CREATE BUBBLE CHART
fig=px.scatter(pd,x='Export_Growth_Percent',y='Import_Growth_Percent',
              
               title="Export vs Import Change YTD %",
                labels={'eExport_Growth_Percent':'Export Change YTD %','Import_Growth_Percent':'Import Change YTD %'},
                 color='Import_Growth_Percent',template='plotly_dark'
                 )
st.plotly_chart(fig)