from flask import Flask, render_template, request, redirect
import yfinance as yf
import pandas as pd

app = Flask(__name__)

# Simulated user portfolio
portfolio = {"cash": 10000, "stocks": {}}

@app.route('/')
def home():
    return render_template("index.html", portfolio=portfolio)

@app.route('/buy', methods=['POST'])
def buy():
    symbol = request.form['symbol'].upper()
    shares = int(request.form['shares'])
    stock = yf.Ticker(symbol)
    price = stock.history(period="1d")['Close'][0]

    cost = price * shares
    if cost <= portfolio['cash']:
        portfolio['cash'] -= cost
        portfolio['stocks'][symbol] = portfolio['stocks'].get(symbol, 0) + shares
    return redirect('/')

@app.route('/sell', methods=['POST'])
def sell():
    symbol = request.form['symbol'].upper()
    shares = int(request.form['shares'])
    if portfolio['stocks'].get(symbol, 0) >= shares:
        stock = yf.Ticker(symbol)
        price = stock.history(period="1d")['Close'][0]
        portfolio['cash'] += price * shares
        portfolio['stocks'][symbol] -= shares
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
