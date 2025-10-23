from flask import Flask, render_template, request
from utils.yaml_tools import check_deleted_keys

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('delete_check.html')

@app.route('/check_delete', methods=['POST'])
def check_delete():
    delete_keys_text = request.form.get('delete_keys', '')
    modified_yaml_text = request.form.get('modified_yaml', '')
    try:
        result = check_deleted_keys(delete_keys_text, modified_yaml_text)
    except Exception as e:
        result = f"❌ 检查失败：{e}"
    return render_template('delete_check.html',
                           delete_keys=delete_keys_text,
                           modified_yaml=modified_yaml_text,
                           result=result)

if __name__ == '__main__':
    app.run(debug=True)
