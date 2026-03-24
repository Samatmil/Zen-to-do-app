import streamlit as st #library to create web app interface

import functions #importing backend file

todos = functions.get_todos() #using backend file to call our function to get the to do lit

def add_todo():
    todo = st.session_state["new_todo_input"]  #getting info from the inputbox below using its key.
    todos.append(todo + "\n") #updating to do list. \n to have new to do in a different line
    functions.write_todos(todos) #writing the updated in todo.tx file
    st.session_state["new_todo_input"] = "" #clearing the inputbox

#note: session_state is a type of object from streamlit library. It works similar to dictionaries,
# with above command we are extracting we are extracting value by providing its key in the bracket

st.title ("My To_Do App") #creating title, subheader and info about the webapp
st.subheader("This is my to do app")
st.write("This app enable you to be more productive")

#creating checkbox item for todo items. we enumerate and  index items to separate out the checked ones
for index, todo in enumerate (todos):
    checkbox= st.checkbox (todo, key=todo) #each todo will get checkbox a unique key
    if checkbox: #removing checked items
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo] #clearing the checked item from session state
        st.rerun ()


#creating an input box, label appears above, placeholder is a hint inside the input box
#on_change is calling a function that will be executed when user press enter in the input box
st.text_input ( label="", placeholder="Enter a todo item", on_change=add_todo, key="new_todo_input")
