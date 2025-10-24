from flask import Flask, render_template, request
from utils.yaml_tools import check_deleted_keys
from utils.add_check_tools import check_added_yaml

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

@app.route('/add_check', methods=['GET', 'POST'])
def add_check():
    result = ""
    before_yaml = after_yaml = added_yaml = ""
    check_value = False

    if request.method == 'POST':
        before_yaml = request.form.get('before_yaml', '')
        after_yaml = request.form.get('after_yaml', '')
        added_yaml = request.form.get('added_yaml', '')
        check_value = request.form.get('check_value') == 'on'
        try:
            result = check_added_yaml(before_yaml, after_yaml, added_yaml, check_value)
        except Exception as e:
            result = f"❌ 检查失败：{e}"

    return render_template('add_check.html',
                           before_yaml=before_yaml,
                           after_yaml=after_yaml,
                           added_yaml=added_yaml,
                           result=result,
                           check_value=check_value)


if __name__ == '__main__':
    app.run(debug=True)
