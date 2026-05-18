import pandas as pd

print("Data is loading please wait...")
df = pd.read_csv('customer_churn_dataset-training-master.csv')

print("\n" + "="*50)
print("CUSTOMER DATA REPORT")
print("="*50)


total_cust = len(df)
avg_age = df['Age'].mean()
total_spend = df['Total Spend'].sum()
avg_spend = df['Total Spend'].mean()

print(f"Total Customers     : {total_cust:,}")
print(f"Average Age         : {avg_age:.1f} saal")
print(f"Total Revenue       : ${total_spend:,.2f}")
print(f"Avg Spend/Customer  : ${avg_spend:,.2f}")

print("\n GENDER BREAKDOWN:")
print("-" * 20)
gender_counts = df['Gender'].value_counts()
for gender, count in gender_counts.items():
    print(f"{gender}: {count:,}")

print("\n" + "-"*60)
print("USAGE FREQUENCY SUMMARY")
print("-" * 60)
max_val = df['Usage Frequency'].max()
max_row = df[df['Usage Frequency'] == max_val].head(5)
min_val = df['Usage Frequency'].min()
min_row = df[df['Usage Frequency'] == min_val].head(5) 
print(f"Maximum usage Frequency ({max_val}):")
print(max_row)

print(f"\nManimum usage Frequency ({min_val}):")
print(min_row)


print("\n" + "-"*50)
print(" TOP 5 HIGHEST SPENDING CUSTOMERS")
print("-"*50)
top_5 = df.sort_values(by='Total Spend', ascending=False).head(5)
print(top_5)


print("\n" + "-"*50)
print(" SUBSCRIPTION TYPE SUMMARY")
print("-"*50)
print(df['Subscription Type'].value_counts())

print("-" * 30)
print(" CONTRACT LENGTH SUMMARY:")
print("-" * 30)
contract_counts = df['Contract Length'].value_counts()
contract_spend = df.groupby('Contract Length')['Total Spend'].mean()
for contract in contract_counts.index:
    count = contract_counts[contract]
    avg_s = contract_spend[contract]
    print(f"{contract:<12}: {count:,} customers (Avg Spend: ${avg_s:,.2f})")

print("\n" + "="*50)
print("Analysis Complete!")