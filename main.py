import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = sns.load_dataset('tips')

# 1. Pairplot - all relationships
sns.pairplot(df, hue='sex')
plt.show()

# 2. Heatmap - correlations
plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.show()

# 3. Violin plot - distribution by category
plt.figure(figsize=(10, 6))
sns.violinplot(x='day', y='total_bill', hue='sex', data=df, split=True)
plt.show()

# 4. Joint plot - bivariate analysis
sns.jointplot(x='total_bill', y='tip', data=df, kind='hex')
plt.show()

# 5. Facet Grid - multiple subplots
g = sns.FacetGrid(df, col='time', row='sex', hue='smoker')
g.map(plt.scatter, 'total_bill', 'tip')
g.add_legend()
plt.show()

# 6. Box + Swarm plot
plt.figure(figsize=(10, 6))
sns.boxplot(x='day', y='total_bill', data=df)
sns.swarmplot(x='day', y='total_bill', data=df, color='black', size=3)
plt.show()