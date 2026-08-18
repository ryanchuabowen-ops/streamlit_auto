import importlib.util
import sys
import subprocess

package_name = "requests"

def strlt_auto(ds, instruct:str):
  if importlib.util.find_spec("streamlit") is None or importlib.util.find_spec("plotly") is None or importlib.util.find_spec("pandas") is None:
    #!pip install streamlit pandas plotly
    subprocess.check_call([sys.executable, "-m", "pip", "install", "streamlit", "pandas", "plotly", "ollama"])

  count = 0
  while count <= 2:
    try:
        import ollama
        response = ollama.chat(model="mistral-nemo", messages=[{'role':'user','content':f"""You are an analyst. Read the following dataset and custom instructions and code a streamlit app. Provide only the app as it would be an input into a variable. Custom Instruction ({instruct}) Read Dataset ({ds})"""}])
        print(response['message']['content'].split("```python")[1].split('```')[0])
        response = response['message']['content'].split("```python")[1].split('```')[0]

        with open("app.py", "w") as file:
            file.write(response)

        #result = subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"],
                #                 capture_output=True,
                #                 text=True,
                #                 timeout = 30)

        #py_compile solved the timeouterror and no shutdown problems, in streamlit run
        #you will indefinitely run if no timeout specified. If you specified timeout,
        #all runs, error-free and those with internal errors will result in timeouterror
        #py_compile doesn't solve the internalised error problem (streamlit does that
        #as stated below). with or without errors, streamlit will say it is a success
        #result = subprocess.run([sys.executable, "-m", "py_compile", "app.py"],
        #                 capture_output=True,
        #                 text=True)
        
        #if result.returncode != 0:
        #        print("Code contains internalised errors!")
        #        raise RuntimeError(result.stderr)

        #exec solves the internalised errors problem by testing app.py directly
        #catches 100% of errors. Use when py_compile doesn't work
        with open("app.py", "r") as f:
            code_to_test = f.read()

        exec(code_to_test, {__name__: "__main__"})

        break

    except subprocess.TimeoutExpired as e:
        #if use streamlit run app.py, error or no error, streamlit will show ok
        #and timeout as streamlit raises error internally in its environment

        #capturing stderr and stdout and analysing them is practically useless
        #If condition will be true either way, in or not in. Will break with or
        #without error. Intended effect of raising runtimeerror not guaranteed.
        captured_stderr = e.stderr if e.stderr else ""
        captured_stdout = e.stdout if e.stdout else ""

        if "Traceback" not in captured_stdout:
           break
        elif "Traceback" not in captured_stderr:
           break

        raise RuntimeError("Is either stealth or non-stealth error", {captured_stdout}, {captured_stderr})
    except Exception as e:
        #re-run generation. Works only with py_compile natively not streamlit run.
        #py_compile sees all errors, streamlit run app.py as stated hides errors
        #internally. py_compile works till it doesn't. exec() reveals 100% of 
        #errors, making the above exception practically useless, only as a 
        #backup. re-run generation
        print(f"Error Exception: {type(e).__name__}: {e}. Restarting generation")
        count += 1
        import time
        time.sleep(3)

#example
#strlt_auto("country,value_or_share Australia,9213456745 Brazil,865503632 Jamaica,142369639 China,11794482", "No additional comments. Only provide code. You can decide how many and what visualisations. Minimum of 2. No lazy effort by simply using dataframe. Have good labelling.")