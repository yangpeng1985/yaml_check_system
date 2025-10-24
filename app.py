from flask import Flask, render_template, request
from utils.yaml_tools import check_deleted_keys
from utils.yaml_tools import load_yaml, check_modify_config
from utils.add_check_tools import check_added_yaml

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check_delete', methods=['GET', 'POST'])
def check_delete():
    # 初始化为空，保证GET访问时页面可正常显示
    delete_keys_text = ''
    modified_yaml_text = ''
    result = ''

    if request.method == 'POST':
        # 仅在POST时执行检查逻辑
        delete_keys_text = request.form.get('delete_keys', '')
        modified_yaml_text = request.form.get('modified_yaml', '')
        try:
            result = check_deleted_keys(delete_keys_text, modified_yaml_text)
        except Exception as e:
            result = f"❌ 检查失败：{e}"

    # 无论GET还是POST都渲染模板
    return render_template(
        'delete_check.html',
        delete_keys=delete_keys_text,
        modified_yaml=modified_yaml_text,
        result=result
    )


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

@app.route('/modify_check', methods=['GET', 'POST'])
def modify_check():
    result = ""
    original_yaml = ""
    modified_yaml = ""
    plan_yaml = ""

    if request.method == 'POST':
        original_yaml = request.form.get("original_yaml", "")
        modified_yaml = request.form.get("modified_yaml", "")
        plan_yaml = request.form.get("plan_yaml", "")

        try:
            original = load_yaml(original_yaml)
            modified = load_yaml(modified_yaml)
            plan = load_yaml(plan_yaml)

            result = check_modify_config(original, modified, plan)

        except Exception as e:
            result = f"❌ YAML格式错误: {e}"

    return render_template("modify_check.html",
                           result=result,
                           original_yaml=original_yaml,
                           modified_yaml=modified_yaml,
                           plan_yaml=plan_yaml)

if __name__ == '__main__':
    app.run(debug=True)
