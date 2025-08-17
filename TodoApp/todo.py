from flask import Flask, render_template, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# Database will be created inside the project folder as "todo.db"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db' 
db = SQLAlchemy(app)

@app.route("/")
def index():
    todos = Todo.query.all() # Gets all todo items from the database
    return render_template("index.html", todos = todos)

@app.route("/complete/<int:id>") # Marks the todo item as completed by todo_id parameter
def completeTodo(id):
   todo = Todo.query.filter_by(id=id).first() # Fetch the todo item from the database
    
   todo.complete = not todo.complete # Toggle the completion status
   db.session.commit() # Save changes to the database
   return redirect(url_for("index"))

@app.route("/add", methods=["POST"])
def addTodo():
   title = request.form.get("title")
   newTodo = Todo(title=title, complete=False) # Create new Todo with complete set to False
   db.session.add(newTodo) # Add to database
   db.session.commit() 
   return redirect(url_for("index"))

@app.route("/delete/<string:id>", methods=["POST"]) # Deletes the todo item by id
def deleteTodo(id):
   todo = Todo.query.filter_by(id=id).first()
   db.session.delete(todo) # Remove from database
   db.session.commit() 
   return redirect(url_for("index"))

# Database model
class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(80))
    complete = db.Column(db.Boolean)

if __name__ == "__main__":
 with app.app_context(): # Create an app context for Flask
    db.create_all() # Creates the database if it does not already exist
 app.run(debug=True) #debug=True restarts app automatically when code changes
