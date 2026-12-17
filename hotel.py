#!/usr/bin/env python
# coding: utf-8

# In[1]:


pip install pandas


# In[2]:


import pandas as pd


# In[3]:


pip install sqlalchemy


# In[4]:


from sqlalchemy import create_engine


# In[5]:


engine=create_engine("mysql+pymysql://root:12345@localhost:3306/hotel_booking")


# In[6]:


pip install pymysql


# In[7]:


hotel=pd.read_sql("select * from hotel_bookings_new",engine)
display(hotel)


# In[11]:


hotel.info()


# In[12]:


hotel.describe()


# In[13]:


hotel.describe(include='object')


# In[14]:


hotel.isnull().sum()


# In[16]:


missing_percentage = (
    hotel.isnull().sum() / len(hotel) * 100
).sort_values(ascending=False)

missing_percentage


# In[17]:


hotel.duplicated().sum()


# In[18]:


hotel = hotel.drop_duplicates()


# In[19]:


hotel.duplicated().sum()


# In[20]:


hotel_bookings = hotel['hotel'].value_counts()

hotel_bookings


# In[23]:


hotel['total_nights'] = (
    hotel['stays_in_weekend_nights'] +
    hotel['stays_in_week_nights']
)
display(hotel['total_nights'])


# In[24]:


hotel_analysis = hotel.groupby('hotel').agg(
    total_bookings=('hotel', 'count'),
    average_adr=('adr', 'mean'),
    average_lead_time=('lead_time', 'mean'),
    total_nights=('total_nights', 'sum')
).reset_index()

hotel_analysis


# In[25]:


hotel_analysis['average_adr'] = hotel_analysis['average_adr'].round(2)

hotel_analysis['average_lead_time'] = (
    hotel_analysis['average_lead_time'].round(2)
)


# In[27]:


hotel['revenue'] = (
    hotel['adr'] *
    hotel['total_nights']
)
display(hotel['revenue'])


# In[28]:


hotel[['adr', 'total_nights', 'revenue']].head()


# In[30]:


total_revenue = hotel['revenue'].sum()

print("Total Revenue:", round(total_revenue, 2))


# In[31]:


total_bookings = len(hotel)

cancelled_bookings = hotel['is_canceled'].sum()

completed_bookings = (
    total_bookings - cancelled_bookings
)

cancellation_rate = (
    cancelled_bookings / total_bookings
) * 100

print("Total Bookings:", total_bookings)
print("Cancelled Bookings:", cancelled_bookings)
print("Completed Bookings:", completed_bookings)
print("Cancellation Rate:", round(cancellation_rate, 2), "%")


# In[32]:


monthly_analysis = hotel.groupby(
    ['arrival_date_year', 'arrival_date_month']
).agg(
    total_bookings=('hotel', 'count'),
    total_nights=('total_nights', 'sum'),
    total_revenue=('revenue', 'sum'),
    cancelled_bookings=('is_canceled', 'sum')
).reset_index()

monthly_analysis


# In[33]:


monthly_analysis['cancellation_rate'] = (
    monthly_analysis['cancelled_bookings'] /
    monthly_analysis['total_bookings']
) * 100

monthly_analysis['cancellation_rate'] = (
    monthly_analysis['cancellation_rate'].round(2)
)


# In[35]:


room_analysis = hotel.groupby(
    'reserved_room_type'
).agg(
    total_bookings=('hotel', 'count'),
    total_nights=('total_nights', 'sum'),
    average_adr=('adr', 'mean'),
    total_revenue=('revenue', 'sum')
).reset_index()
display(room_analysis)


# In[36]:


room_analysis['average_adr'] = (
    room_analysis['average_adr'].round(2)
)

room_analysis['total_revenue'] = (
    room_analysis['total_revenue'].round(2)
)

room_analysis


# In[38]:


market_analysis = hotel.groupby(
    'market_segment'
).agg(
    total_bookings=('hotel', 'count'),
    total_revenue=('revenue', 'sum'),
    cancelled_bookings=('is_canceled', 'sum')
).reset_index()
display(market_analysis)


# In[34]:


bins = [0, 30, 60, 90, 180, float('inf')]

labels = [
    '0-30 Days',
    '31-60 Days',
    '61-90 Days',
    '91-180 Days',
    '181+ Days'
]

hotel['lead_time_group'] = pd.cut(
    hotel['lead_time'],
    bins=bins,
    labels=labels,
    include_lowest=True
)
display(bins)


# In[35]:


lead_analysis = hotel.groupby(
    'lead_time_group',
    observed=True
).agg(
    total_bookings=('hotel', 'count'),
    cancelled_bookings=('is_canceled', 'sum'),
    average_adr=('adr', 'mean')
).reset_index()
display(lead_analysis)


# In[43]:


reservation_status = (
    hotel['reservation_status']
    .value_counts()
    .reset_index()
)

reservation_status.columns = [
    'reservation_status',
    'total_bookings'
]
display(reservation_status)


# In[14]:


hotel_revenue = (
    hotel.groupby('hotel')['revenue']
      .sum()
      .reset_index()
      .sort_values('revenue', ascending=False)
)
display(hotel_revenue)


# In[9]:


import matplotlib.pyplot as plt

hotel_bookings = hotel['hotel'].value_counts()

plt.figure(figsize=(8, 5))
plt.bar(hotel_bookings.index, hotel_bookings.values)

plt.title('Total Bookings by Hotel')
plt.xlabel('Hotel')
plt.ylabel('Number of Bookings')

plt.show()


# In[16]:


hotel_revenue = (
    hotel.groupby('hotel')['revenue']
      .sum()
      .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(hotel_revenue.index, hotel_revenue.values)

plt.title('Total Revenue by Hotel')
plt.xlabel('Hotel')
plt.ylabel('Revenue')

plt.show()


# In[17]:


month_order = {
    'January': 1,
    'February': 2,
    'March': 3,
    'April': 4,
    'May': 5,
    'June': 6,
    'July': 7,
    'August': 8,
    'September': 9,
    'October': 10,
    'November': 11,
    'December': 12
}

hotel['month_number'] = hotel['arrival_date_month'].map(month_order)


# In[18]:


monthly_bookings = (
    hotel.groupby(
        ['arrival_date_year', 'month_number']
    )
    .size()
    .reset_index(name='total_bookings')
)


# In[19]:


plt.figure(figsize=(10, 5))

plt.plot(
    monthly_bookings['month_number'],
    monthly_bookings['total_bookings'],
    marker='o'
)

plt.title('Monthly Booking Trend')
plt.xlabel('Month Number')
plt.ylabel('Total Bookings')

plt.xticks(range(1, 13))

plt.show()


# In[20]:


monthly_revenue = (
    hotel.groupby(
        ['arrival_date_year', 'month_number']
    )['revenue']
    .sum()
    .reset_index()
)


# In[21]:


plt.figure(figsize=(10, 5))

plt.plot(
    monthly_revenue['month_number'],
    monthly_revenue['revenue'],
    marker='o'
)

plt.title('Monthly Revenue Trend')
plt.xlabel('Month Number')
plt.ylabel('Total Revenue')

plt.xticks(range(1, 13))

plt.show()


# In[22]:


import seaborn as sns

plt.figure(figsize=(7, 5))

sns.countplot(
    data=hotel,
    x='is_canceled'
)

plt.title('Booking Cancellation Status')
plt.xlabel('Cancellation Status')
plt.ylabel('Number of Bookings')

plt.show()


# In[24]:


cancellation_hotel = (
    hotel.groupby('hotel')['is_canceled']
      .mean() * 100
)

cancellation_hotel


# In[25]:


plt.figure(figsize=(8, 5))

sns.barplot(
    x=cancellation_hotel.index,
    y=cancellation_hotel.values
)

plt.title('Cancellation Rate by Hotel')
plt.xlabel('Hotel')
plt.ylabel('Cancellation Rate (%)')

plt.show()


# In[26]:


room_revenue = (
    hotel.groupby('reserved_room_type')['revenue']
      .sum()
      .sort_values(ascending=False)
)


# In[27]:


plt.figure(figsize=(10, 5))

sns.barplot(
    x=room_revenue.index,
    y=room_revenue.values
)

plt.title('Revenue by Room Type')
plt.xlabel('Room Type')
plt.ylabel('Total Revenue')

plt.show()


# In[28]:


market_bookings = (
    hotel['market_segment']
    .value_counts()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 5))

sns.barplot(
    x=market_bookings.index,
    y=market_bookings.values
)

plt.title('Bookings by Market Segment')
plt.xlabel('Market Segment')
plt.ylabel('Number of Bookings')

plt.xticks(rotation=45)

plt.show()


# In[30]:


plt.figure(figsize=(8, 5))

sns.boxplot(
    data=hotel,
    x='hotel',
    y='adr'
)

plt.title('ADR Distribution by Hotel')
plt.xlabel('Hotel')
plt.ylabel('Average Daily Rate (ADR)')

plt.show()


# In[31]:


plt.figure(figsize=(10, 5))

sns.histplot(
    data=hotel,
    x='lead_time',
    bins=30,
    kde=True
)

plt.title('Distribution of Booking Lead Time')
plt.xlabel('Lead Time (Days)')
plt.ylabel('Number of Bookings')

plt.show()


# In[36]:


lead_cancellation = (
    hotel.groupby('lead_time_group', observed=True)['is_canceled']
      .mean() * 100
)

lead_cancellation


# In[37]:


plt.figure(figsize=(9, 5))

sns.barplot(
    x=lead_cancellation.index,
    y=lead_cancellation.values
)

plt.title('Cancellation Rate by Booking Lead Time')
plt.xlabel('Lead Time Group')
plt.ylabel('Cancellation Rate (%)')

plt.xticks(rotation=20)

plt.show()


# In[38]:


plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=hotel,
    x='lead_time',
    y='adr'
)

plt.title('Lead Time vs ADR')
plt.xlabel('Lead Time (Days)')
plt.ylabel('ADR')

plt.show()


# In[39]:


monthly_hotel = (
    hotel.groupby(
        ['arrival_date_year', 'month_number', 'hotel']
    )
    .size()
    .reset_index(name='bookings')
)


# In[40]:


plt.figure(figsize=(11, 5))

sns.lineplot(
    data=monthly_hotel,
    x='month_number',
    y='bookings',
    hue='hotel',
    marker='o'
)

plt.title('Monthly Bookings by Hotel')
plt.xlabel('Month Number')
plt.ylabel('Number of Bookings')

plt.xticks(range(1, 13))

plt.show()


# In[41]:


status_count = hotel['reservation_status'].value_counts()

plt.figure(figsize=(9, 5))

sns.barplot(
    x=status_count.index,
    y=status_count.values
)

plt.title('Reservation Status Distribution')
plt.xlabel('Reservation Status')
plt.ylabel('Number of Reservations')

plt.xticks(rotation=30)

plt.show()


# In[42]:


numeric_columns = [
    'is_canceled',
    'lead_time',
    'stays_in_weekend_nights',
    'stays_in_week_nights',
    'adults',
    'children',
    'babies',
    'adr',
    'total_nights',
    'revenue'
]

correlation = hotel[numeric_columns].corr()


# In[43]:


plt.figure(figsize=(12, 8))

sns.heatmap(
    correlation,
    annot=True,
    fmt='.2f'
)

plt.title('Correlation Heatmap of Hotel Booking Variables')

plt.show()


# In[ ]:




