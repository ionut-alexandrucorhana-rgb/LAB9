from flask import Flask, request
import logging

# Configurăm logging-ul pentru a salva într-un fișier și a afișa în terminal
logger = logging.getLogger()
logger.setLevel(logging.DEBUG)

# Configurăm handler-ul pentru fișier
file_handler = logging.FileHandler('server.log')
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(logging.Formatter('%(asctime)s %(levelname)s %(name)s %(threadName)s : %(message)s'))

# Configurăm handler-ul pentru terminal (stream)
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)
console_handler.setFormatter(logging.Formatter('%(asctime)s %(levelname)s %(name)s %(threadName)s : %(message)s'))

# Adăugăm ambii handleri la logger
logger.addHandler(file_handler)
logger.addHandler(console_handler)

# Creăm o instanță a aplicației Flask
app = Flask(__name__)

@app.route('/api/date/', methods=['GET', 'POST'])
def apiData():
    # Extragerea mesajelor de log din parametrii URL-ului sau din body-ul cererii
    debug_message = request.args.get('debug') or request.form.get('debug')
    info_message = request.args.get('info') or request.form.get('info')
    warning_message = request.args.get('warning') or request.form.get('warning')
    error_message = request.args.get('error') or request.form.get('error')
    critical_message = request.args.get('critical') or request.form.get('critical')

    # Logăm fiecare mesaj doar dacă are valoare
    if debug_message:
        app.logger.debug(debug_message)
    if info_message:
        app.logger.info(info_message)
    if warning_message:
        app.logger.warning(warning_message)
    if error_message:
        app.logger.error(error_message)
    if critical_message:
        app.logger.critical(critical_message)

    return "Hello World!"

# Pornim serverul
if __name__ == '__main__':
    app.run(debug=True)
