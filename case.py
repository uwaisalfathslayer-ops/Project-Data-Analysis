import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('StudentsPerformance.csv')

print('Menampilkan 5 data pertama')
print(df.head())

print('Menampilkan 5 data terakhir')
print(df.tail())

print('Menampilkan semua informasi')
print(df.info())

print('Menjelaskan data numerik/angka secara detail')
print(df.describe())

#=======================================================================================
#          Histogram Type
#========================================================================================

df['writing score'].plot(kind='hist', bins=7, color='teal', edgecolor='black')

plt.title('Writing Enthusiasm Score')
plt.xlabel('Score')
plt.ylabel('Value')
plt.grid(axis='y', linestyle='--', alpha=0.9)

plt.tight_layout()
plt.savefig('writing_score_data.png')
# plt.show()
plt.close()

#=======================================================================================
#          Bar Type V/H
#========================================================================================

race_counts = df['reading score'].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(8, 5))
race_counts.plot(kind='barh', color='skyblue', edgecolor='black', ax=ax)

ax.set_title('Number of Students by reading score Group', fontsize=14, fontweight='bold')
ax.set_xlabel('reading score Group', fontsize=12)
ax.set_ylabel('Student Count', fontsize=12)
ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
ax.grid(axis='y', linestyle='--', alpha=0.7)

plt.tight_layout()
plt.savefig('reading score Group.png')
# plt.show()
plt.close()

#=======================================================================================
#          Pie Chart
#========================================================================================

plt.figure(figsize=(8, 5))

group_counts = df['race/ethnicity'].value_counts()

fig, ax = plt.subplots(figsize=(6, 6))

ax.pie(
    group_counts, 
    labels=group_counts.index,
    autopct='%1.1f%%',
    startangle=90,
    colors=['skyblue', 'lightgreen', 'salmon', 'gold', 'orchid'],
    wedgeprops={'edgecolor':'black', 'linewidth': 1}
)

ax.set_title('Distribution of Students by Race/Ethnicity Group', fontsize=14, fontweight='bold', pad=15)

plt.tight_layout()
plt.savefig('reading score Group.png')
# plt.show()
plt.close()

#=======================================================================================
#          Scatter Plot
#========================================================================================

fig, ax = plt.subplots(figsize=(8, 6))

ax.scatter(
    df['math score'],
    df['reading score'],
    color='teal',
    edgecolor='black',
    s=100,
    alpha=0.8
)

ax.set_title('Relationship Between math and Reading Scores', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Math score', fontsize=12)
ax.set_ylabel('Reading Score', fontsize=12)

ax.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.savefig('reading n math score group.png')
# plt.show()
plt.close()

#=======================================================================================
#          Box Plot
#========================================================================================

fig, ax = plt.subplots(figsize=(8, 6))
sorted_categories = sorted(df['race/ethnicity'].dropna().unique())

grouped_data = [df[df['race/ethnicity'] == category]['reading score'].dropna() for category in sorted_categories]

ax.boxplot(
    grouped_data,
    labels=sorted_categories,
    patch_artist=True,
    boxprops={'facecolor': 'lightblue', 'edgecolor': 'black'},
    medianprops={'color': 'gray', 'linestyle': '--'},
    capprops={'color': 'black'},
    flierprops={'marker': 'o', 'markerfacecolor': 'salmon', 'markersize': 6}
)

ax.set_title('Reading Score Distribution by Race/Ethnicity Group', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Race/Ethnicity Group', fontsize=12)
ax.grid(True, axis='y', linestyle=':', alpha=0.5)

plt.tight_layout()
plt.savefig('ethnicity_boxplot.png')
# plt.show()
plt.close()