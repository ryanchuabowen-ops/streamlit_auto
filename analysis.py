from strlt_auto import strlt_auto as strauto
import pandas as pd

abl = pd.read_csv("./abalone.csv")
abl = abl[["Sex", "Diameter", "Shucked weight", "Viscera weight"] ]

abl['Shucked weight'] = pd.cut(abl['Shucked weight'], bins=10, labels=[0,1,2,3,4,5,6,7,8,9])
abl = pd.pivot_table(abl, values=["Diameter",'Viscera weight'], index=["Shucked weight"], columns=["Sex"], aggfunc={'Diameter':"mean", 'Viscera weight':['mean','median']})

print(abl)

# DO NOT give instructions that are too long or confusing.
strauto(abl,  """No additional comments. Only provide code. You can decide how many and what visualisations. Minimum of 2, highly prefer to be more than the minimum. No lazy effort by simply using dataframe or empty. Have good labelling. DO exploratory and descriptive analyses properly. Adopt the pre-amble ```python and tail ``` for encapsulating the code. Hardcode the dataframe accessible from within code to avoid FileNotFoundError: [Errno 2] No such file or directory: 'dataset.csv'. Calling st.pyplot() without providing a figure argument has been deprecated and will be removed in a later version as it requires the use of Matplotlib's global figure object, which is not thread-safe.

To future-proof this code, you should pass in a figure as shown below:

fig, ax = plt.subplots()
ax.scatter([1, 2, 3], [1, 2, 3])
# other plotting actions...
st.pyplot(fig)""")


##### Standard Recommended Instructions #####
#"""No additional comments. Only provide code. You can decide how many and what visualisations. Minimum of 2. No lazy effort by simply using dataframe. Have good labelling. Hardcode the dataframe accessible from within code to avoid FileNotFoundError: [Errno 2] No such file or directory: 'dataset.csv'. Calling st.pyplot() without providing a figure argument has been deprecated and will be removed in a later version as it requires the use of Matplotlib's global figure object, which is not thread-safe.

#To future-proof this code, you should pass in a figure as shown below:

#fig, ax = plt.subplots()
#ax.scatter([1, 2, 3], [1, 2, 3])
## other plotting actions...
#st.pyplot(fig)"""
