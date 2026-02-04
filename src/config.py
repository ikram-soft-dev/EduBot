import os

class Config:
    OPENAI_API_BASE = os.getenv('OPENAI_API_BASE', 'https://inference.canopywave.io/v1')
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '_85Y_o0OWoEjzPVtY05DET3WNRZAU1kYUGDEYZK3UBc')
    MODEL_NAME = os.getenv('MODEL_NAME', 'moonshotai/kimi-k2-thinking')
    TEMPERATURE = float(os.getenv('TEMPERATURE', '0.7'))
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-key-change-in-production')