# Importa de un paquete llamado flask, una clase llamada Flask
from flask import Flask, render_template, request
from entities.animal import Animal
from entities.palindromo import Palindrome
from entities.random import Randomizer
import random

# Se crea un objeto a partir del constructor de la clase Flask
app = Flask(__name__)

@app.route("/")
def index():
    return render_template('index.html')

@app.route("/animals")
def animals():
    animals = Animal.get_list()
    return render_template('animals.html', animals=animals)

@app.route("/palindrome", methods=['GET', 'POST'])
def palindrome():
    if request.method == 'POST':
        input_phrase = request.form.get('input_phrase', '')
        pal = Palindrome(input_phrase)
        result = pal.is_palindrome()
        return render_template('result.html', result=result)
    return render_template('palindrome.html')

@app.route("/random", methods=['GET', 'POST'])
def random():
    if request.method == 'POST':
        number_one = int(request.form.get('numberOne', 0))
        number_two = int(request.form.get('numberTwo', 0))
        number_three = int(request.form.get('numberThree', 0))
        rand = Randomizer(number_one, number_two, number_three)
        result = rand.is_the_same()
        return render_template('randomresult.html', result=result)
    return render_template('random.html')

if __name__ == "__main__":
    app.run()