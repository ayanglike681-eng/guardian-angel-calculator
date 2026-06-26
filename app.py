from flask import Flask, render_template, request, jsonify
from calculator_core import ElementalNameCalculator

app = Flask(__name__)
calculator = ElementalNameCalculator()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    name = data.get('name', '').strip()
    planet = data.get('planet', '月亮')

    if not name:
        return jsonify({"error": "请输入名字"}), 400

    try:
        # Run the full calculation using the real core logic
        result = calculator.calculate_full_name(name)

        # Format planetary names for the frontend
        planetary_names_formatted = {}
        shifter = calculator.power_name_shifter
        for p, hebrew_name in result['planetary_guardians'].items():
            planetary_names_formatted[p] = {
                'hebrew': hebrew_name,
                'sound': shifter.transliterate(hebrew_name)
            }

        # Format power names for the frontend
        power_names_formatted = []
        for pn in result['power_names']:
            power_names_formatted.append({
                'generation': pn['generation'],
                'hebrew': pn['hebrew'],
                'sound': pn['latin']
            })

        return jsonify({
            "hebrew_name": result['final_result'],
            "pronunciation": result['final_latin'],
            "total_value": result['total_value'],
            "adjusted_value": result['adjusted_value'],
            "english_words": result['english_words'],
            "planetary_names": planetary_names_formatted,
            "power_names": power_names_formatted,
            "tetragrammaton": result['tetragrammaton'],
            "ritual_text": result['ritual_text']
        })

    except Exception as e:
        return jsonify({"error": f"计算出错: {str(e)}"}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
