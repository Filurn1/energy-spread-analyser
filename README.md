# Energy Spread Analyser

A Python tool for analysing energy market dynamics, 
with a focus on the spark spread — the key profitability 
metric for gas-fired power generation.

## What it does
- Pulls 2 years of real Natural Gas and Brent Crude market data
- Calculates the spark spread (electricity price vs gas generation cost)
- Visualises profit/loss periods for gas power plant operation
- Built as part of my transition into energy trading

## Key concepts
- **Spark spread:** electricity price minus the cost of generating 
  it from gas. Positive = profitable to run the plant.
- **Heat rate:** units of gas needed to produce 1 unit of electricity (~7.5)
- **Volatility:** rolling 30-day standard deviation of daily returns

## Data source
Market data via Yahoo Finance (yfinance). 
European electricity prices via ENTSO-E Transparency Platform (coming soon).

## Tech stack
Python, pandas, numpy, matplotlib, yfinance

## Background
Built by a professional poker player transitioning into energy 
trading — applying 15 years of probabilistic thinking and risk management 
to energy markets.
