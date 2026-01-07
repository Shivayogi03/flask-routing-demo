from flask import Flask,render_template
FAI=Flask(__name__)

@FAI.route('/first')
def first():
    return'stringg'

@FAI.route('/second')
def second():
    return 'second stringggu'

@FAI.route('/data')
def data():
    return render_template('try.html',name='yogi',age=22)

FAI.run(debug=True)