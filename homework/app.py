from flask import Flask, request, jsonify
from sequence import get_fibonacci

app = Flask(__name__)

@app.route('/fibonacci', methods=['GET'])
def get_fib():
    n_str = request.args.get('n')

    if n_str is None:
        return jsonify({"error": "Parameter 'n' is required"}), 400

    try:
        n = int(n_str)
        if n < 0:
            return jsonify({"error": "N must be non-negative"}), 400
    except ValueError:
        return jsonify({"error": "N must be an integer"}), 400

    sequence = get_fibonacci(n)
    return jsonify({
        "n": n,
        "sequence": sequence
    })

if __name__ == '__main__':
    app.run(debug=True)
