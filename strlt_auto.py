import importlib.util
import sys
import subprocess

package_name = "requests"

def strlt_auto(ds, instruct:str):
  if importlib.util.find_spec("streamlit") is None or importlib.util.find_spec("plotly") is None or importlib.util.find_spec("pandas") is None:
    #!pip install streamlit pandas plotly
    subprocess.check_call([sys.executable, "-m", "pip", "install", "streamlit", "pandas", "plotly", "ollama"])


  import ollama
  response = ollama.chat(model="mistral-nemo", messages=[{'role':'user','content':f"""You are an analyst. Read the following dataset and custom instructions and code a streamlit app. Provide only the app as it would be an input into a variable. Custom Instruction ({instruct}) Read Dataset ({ds})"""}])
  print(response['message']['content'].split("```python")[1].split('```')[0])
  response = response['message']['content'].split("```python")[1].split('```')[0]

  with open("app.py", "w") as file:
      file.write(response)

  subprocess.check_call([sys.executable, "-m", "streamlit", "run", "app.py"])

strlt_auto("country,value_or_share Australia,9213456745 Brazil,865503632 Jamaica,142369639 China,11794482", "No additional comments. Only provide code. You can decide how many and what visualisations. Minimum of 2. No lazy effort by simply using dataframe. Have good labelling.")