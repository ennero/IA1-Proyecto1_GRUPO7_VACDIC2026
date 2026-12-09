"""
Funciones para crear respuestas JSON 
"""

from flask import jsonify


def ok(data=None, codigo=200):
    return jsonify({"ok": True, "data": data}), codigo


def error(mensaje, codigo=400):
    return jsonify({"ok": False, "error": mensaje}), codigo
