### Recommended Custom Instructions ###

##### For correcting empty streamlit dashboards #####
"""No additional comments. Only provide code. You can decide how many and what visualisations. Minimum of 2, highly prefer to be more than the minimum. No lazy effort by simply using dataframe or empty. Have good labelling. DO exploratory and descriptive analyses properly. Adopt the pre-amble ```python and tail ``` for encapsulating the code. Hardcode the dataframe accessible from within code to avoid FileNotFoundError: [Errno 2] No such file or directory: 'dataset.csv'. Calling st.pyplot() without providing a figure argument has been deprecated and will be removed in a later version as it requires the use of Matplotlib's global figure object, which is not thread-safe.

To future-proof this code, you should pass in a figure as shown below:

fig, ax = plt.subplots()
ax.scatter([1, 2, 3], [1, 2, 3])
####### other plotting actions...
st.pyplot(fig)"""

##### For correcting No dataset.csv error #####
"""No additional comments. Only provide code. You can decide how many and what visualisations. Minimum of 2. No lazy effort by simply using dataframe. Have good labelling. Hardcode the dataframe accessible from within code to avoid FileNotFoundError: [Errno 2] No such file or directory: 'dataset.csv'. Calling st.pyplot() without providing a figure argument has been deprecated and will be removed in a later version as it requires the use of Matplotlib's global figure object, which is not thread-safe.

To future-proof this code, you should pass in a figure as shown below:

fig, ax = plt.subplots()
ax.scatter([1, 2, 3], [1, 2, 3])

####### other plotting actions...
st.pyplot(fig)"""

##### For correcting st.pyplot outdated nature #####
"""No additional comments. Only provide code. You can decide how many and what visualisations. Minimum of 2. No lazy effort by simply using dataframe. Have good labelling. Calling st.pyplot() without providing a figure argument has been deprecated and will be removed in a later version as it requires the use of Matplotlib's global figure object, which is not thread-safe.

To future-proof this code, you should pass in a figure as shown below:

fig, ax = plt.subplots()
ax.scatter([1, 2, 3], [1, 2, 3])

####### other plotting actions...
st.pyplot(fig)"""

##### For correcting no visualisation #####
"""No additional comments. Only provide code. You can decide how many and what visualisations. Minimum of 2. No lazy effort by simply using dataframe. Have good labelling."""
