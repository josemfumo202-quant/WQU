import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data_path="./data/mexico-real-estate-combined-clean.csv"
data=pd.read_csv(data_path)

print(f"dimensions: {data.shape[0]} rows and {data.shape[1]} columns")
data.head()

corr_price_data=(
    data["area_m2"]
    .corr(data["price_usd"])
)
print(f"correlation of area and price = {corr_price_data:.4f}")

corr_matrix=(
    data
    .select_dtypes("number")
    .corr()
)
corr_matrix

# Create a figure
fig, ax = plt.subplots()

# Create the heatmap using Seaborn
# annot=True adds the numbers to the boxes
# cmap="coolwarm" creates a nice Red (hot/positive) to Blue (cold/negative) spectrum
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", ax=ax)

ax.set_title("Correlation Matrix of Real Estate Data")
plt.show()

(
    data.head()
)
#split the data by state and calculate the correlation of area and price for each state
(
    data.groupby("state")
    [["area_m2", "price_usd"]]
)
#apply the correlation function to each group
(
    data
    .groupby("state")
    [["area_m2", "price_usd"]]
    .corr()
    .head() # <-- to only view the top 5 rows. 
)

(
    data
    .groupby("state")
    [["area_m2", "price_usd"]]
    .corr()
    .iloc[:, 1]# iloc=interger location, 1=price_usd column
    .head(10) # <-- to only view the top 10 rows
)

(
    data
    .groupby("state")
    [["area_m2", "price_usd"]]
    .corr()
    .iloc[:, 1]
    .xs("area_m2", level=1) #xs= cross section, level=1=area_m2 column
    .head() # <-- to only view the top 5 rows
)

(
    data
    .groupby("state")[["area_m2", "price_usd"]] #Split + select columns
    .corr() #Apply correlation matrix per state
    .iloc[:, 1] #Select price_usd column
    .xs("area_m2", level=1)#Extract area_m2 row per state
    .sort_values(ascending=False)# Rank states from strongest to weakest
    .head()   # <-- to only view the top 5 rows
)

# Calculate correlation by state over all code

correlations_by_state = (
    data
    .groupby("state")
    [["area_m2", "price_usd"]]
    .corr()                          # Build correlation matrix per state
    .iloc[:, 1]                      # Keep only the price_usd column
    .xs("area_m2", level=1)          # Extract one correlation value per state
    .sort_values(ascending=False)    # Rank strongest to weakest
)

print(correlations_by_state.head(5))
print("\n... and the bottom 5 ...\n")
print(correlations_by_state.tail(5))

#correlation by properties type using split apply combine
# Calculate correlation by property_type
correlations_by_prop = (
    data
    .groupby("property_type")   # groupby `"property_type"`
    [["area_m2", "price_usd"]]    # we select by the `"area_m2"` and `"price_usd"` columns
    .corr()
    .iloc[:, 1]
    .xs("area_m2", level=1) # extracts the `"area_m2"` correlation value from the inner index level.
)

print(correlations_by_prop)

# Create new column
df= (
    data.assign(price_per_m2 = lambda x: x["price_usd"]/x["area_m2"])
)
df.head()

fig, ax= plt.subplots()

#scatter plot
ax.scatter(x=df["area_m2"], y=df["price_per_m2"])

ax.set_title("are larger properties cheaper per unit?")
ax.set_xlabel("area [SQ meters]")
ax.set_ylabel("price per m2 [USD/M2]")

plt.show()