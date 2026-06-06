import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data={'name':['ansh','sahil','jayan','anurag',],'age':[20,21,23,22]}

df=pd.DataFrame(data)
sns.lineplot(x=df.index,y='age',data=df)
plt.xlabel('index')
plt.ylabel('age')
plt.title('age line plot')
plt.show()