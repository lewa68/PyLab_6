import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def mission():
    return render_template('mission.html')

@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/promotion')
def promotion():
    return render_template('promotion.html')

@app.route('/image_mars')
def image_mars():
    return render_template('image_mars.html')

@app.route('/astronaut_selection', methods=['GET', 'POST'])
def astronaut_selection():
    professions = [
        "инженер-исследователь", "пилот", "строитель", "экзобиолог", "врач",
        "инженер по терраформированию", "климатолог", "специалист по радиационной защите",
        "астрогеолог", "гляциолог", "инженер жизнеобеспечения", "метеоролог",
        "оператор марсохода", "киберинженер", "штурман", "пилот дронов"
    ]
    if request.method == 'POST':
        pass
    return render_template('astronaut_selection.html', professions=professions)

@app.route('/results/<nickname>/<int:level>/<float:rating>')
def results(nickname, level, rating):
    return render_template('results.html', nickname=nickname, level=level, rating=rating)

@app.route('/photo/<nickname>', methods=['GET', 'POST'])
def photo(nickname):
    filename = None
    if request.method == 'POST':
        file = request.files.get('file')
        if file and file.filename:
            filename = f"{nickname}.jpg"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
    if os.path.exists(os.path.join(app.config['UPLOAD_FOLDER'], f"{nickname}.jpg")):
        filename = f"{nickname}.jpg"
    return render_template('photo.html', nickname=nickname, filename=filename)

@app.route('/carousel')
def carousel():
    return render_template('carousel.html')

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080, debug=True)