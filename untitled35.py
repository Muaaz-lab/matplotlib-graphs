import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.plot(x, y)
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.title('Simple Line Plot')
plt.show()
plt.plot(x, y, 
         color='red',      # Line color
         linewidth=2,      # Line thickness
         linestyle='--',   # Line style
         marker='o',       # Data point markers
         label='data')     # For legend
plt.legend()
plt.grid(True)
import numpy as np

array1 = np.array([1, 2, 3])
array2 = np.array([4, 5, 6])
result = array1 + array2  # [5, 7, 9]
array1 += array2

array1 = np.array([[1, 2], [3, 4]])
array2 = np.array([10, 20])
result = array1 + array2  # [[11, 22], [13, 24]]

result = np.zeros_like(array1)
np.add(array1, array2, out=result)
import pandas as pd

df1 = pd.DataFrame({'key': ['A', 'B', 'C'], 'value1': [1, 2, 3]})
df2 = pd.DataFrame({'key': ['B', 'C', 'D'], 'value2': [4, 5, 6]})

result1 = df1.merge(df2, on='key')

result2 = pd.merge(df1, df2, on='key')
df1.merge(df2, on='key', how='inner')   # Default
df1.merge(df2, on='key', how='left')
df1.merge(df2, on='key', how='right')
df1.merge(df2, on='key', how='outer')

df1.merge(df2, left_on='key1', right_on='key2')

df1.merge(df2, on=['key1', 'key2'])
import nbformat
from nbconvert import PythonExporter

with open('notebook.ipynb') as f:
    nb = nbformat.read(f, as_version=4)
    
exporter = PythonExporter()
python_code, _ = exporter.from_notebook_node(nb)

with open('notebook.py', 'w') as f:
    f.write(python_code)
    
import matplotlib.pyplot as plt

plt.plot(x, y)
plt.title('My Plot')

plt.savefig('filename.png')
plt.savefig('plot.png', 
            dpi=300,           # Higher resolution
            bbox_inches='tight',  # Remove extra whitespace
            transparent=True,   # Transparent background
            format='png')       # File format
fig, ax = plt.subplots()
ax.plot(x, y)
fig.savefig('plot.png')
plt.plot(x, y)
plt.xlabel('X')
plt.ylabel('Y')
plt.savefig('my_plot.png', dpi=150, bbox_inches='tight')
plt.show()  # Show after saving
