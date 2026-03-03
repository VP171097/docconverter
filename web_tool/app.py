import os
import tempfile
from flask import Flask, request, send_file, render_template, redirect, url_for, flash, after_this_request
from werkzeug.utils import secure_filename

from utils import (
    word_to_pdf,
    pdf_to_word,
    merge_pdfs,
    unlock_pdf,
    split_pdf,
    rotate_pdf,
    compress_pdf,
    watermark_pdf,
)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-change-this-in-production")
# limit uploads to 50MB per request
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024

# use a persistent folder, cleaned after each request
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'web_tool', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

ALLOWED_DOCX = {"docx"}
ALLOWED_PDF = {"pdf"}


def allowed_file(filename, allowed_set):
    return filename and '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_set


def _schedule_cleanup(paths: list[str]):
    """Delete the given file paths after the response has been constructed."""
    @after_this_request
    def cleanup(response):
        for p in paths:
            try:
                os.remove(p)
            except Exception:
                pass
        return response
    return cleanup


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/convert/word-to-pdf', methods=['POST'])
def route_word_to_pdf():
    file = request.files.get('file')
    if not file or not allowed_file(file.filename, ALLOWED_DOCX):
        flash('Invalid or missing .docx file')
        return redirect(url_for('index'))

    filename = secure_filename(file.filename)
    input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], filename.rsplit('.', 1)[0] + '.pdf')
    file.save(input_path)
    try:
        word_to_pdf(input_path, output_path)
    except ValueError as e:
        flash(f'Error: {str(e)}')
        return redirect(url_for('index'))
    except Exception as e:
        flash(f'Conversion failed: {str(e)}')
        return redirect(url_for('index'))
    _schedule_cleanup([input_path, output_path])
    return send_file(output_path, as_attachment=True)


@app.route('/convert/pdf-to-word', methods=['POST'])
def route_pdf_to_word():
    file = request.files.get('file')
    if not file or not allowed_file(file.filename, ALLOWED_PDF):
        flash('Invalid or missing .pdf file')
        return redirect(url_for('index'))

    filename = secure_filename(file.filename)
    input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], filename.rsplit('.', 1)[0] + '.docx')
    file.save(input_path)
    try:
        pdf_to_word(input_path, output_path)
    except Exception as e:
        flash(f'Conversion failed: {str(e)}')
        return redirect(url_for('index'))
    _schedule_cleanup([input_path, output_path])
    return send_file(output_path, as_attachment=True)


@app.route('/merge-pdf', methods=['POST'])
def route_merge_pdf():
    files = request.files.getlist('files')
    if not files:
        flash('No files provided')
        return redirect(url_for('index'))

    paths = []
    for f in files:
        if f and allowed_file(f.filename, ALLOWED_PDF):
            filename = secure_filename(f.filename)
            path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            f.save(path)
            paths.append(path)
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], 'merged.pdf')
    try:
        merge_pdfs(paths, output_path)
    except Exception as e:
        flash(f'Merge failed: {str(e)}')
        return redirect(url_for('index'))
    _schedule_cleanup(paths + [output_path])
    return send_file(output_path, as_attachment=True)


@app.route('/unlock-pdf', methods=['POST'])
def route_unlock_pdf():
    file = request.files.get('file')
    password = request.form.get('password', '')
    if not file or not allowed_file(file.filename, ALLOWED_PDF):
        flash('Invalid or missing .pdf file')
        return redirect(url_for('index'))

    filename = secure_filename(file.filename)
    input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], filename.rsplit('.', 1)[0] + '_unlocked.pdf')
    file.save(input_path)
    try:
        unlock_pdf(input_path, output_path, password)
    except ValueError as e:
        flash(str(e))
        return redirect(url_for('index'))
    _schedule_cleanup([input_path, output_path])
    return send_file(output_path, as_attachment=True)


@app.route('/split-pdf', methods=['POST'])
def route_split_pdf():
    file = request.files.get('file')
    start = int(request.form.get('start', 0))
    end = request.form.get('end')
    end = None if end in (None, '') else int(end)
    if not file or not allowed_file(file.filename, ALLOWED_PDF):
        flash('Invalid or missing PDF')
        return redirect(url_for('index'))
    filename = secure_filename(file.filename)
    input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], filename.rsplit('.', 1)[0] + f'_split_{start}_{end or "end"}.pdf')
    file.save(input_path)
    try:
        split_pdf(input_path, output_path, start, end)
    except Exception as e:
        flash(f'Split failed: {str(e)}')
        return redirect(url_for('index'))
    _schedule_cleanup([input_path, output_path])
    return send_file(output_path, as_attachment=True)


@app.route('/rotate-pdf', methods=['POST'])
def route_rotate_pdf():
    file = request.files.get('file')
    angle = int(request.form.get('angle', 0))
    pages = request.form.get('pages')  # comma separated indices
    if not file or not allowed_file(file.filename, ALLOWED_PDF):
        flash('Invalid or missing PDF')
        return redirect(url_for('index'))
    pages_list = None
    if pages:
        pages_list = [int(x) for x in pages.split(',') if x.strip().isdigit()]
    filename = secure_filename(file.filename)
    input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], filename.rsplit('.', 1)[0] + f'_rotated.pdf')
    file.save(input_path)
    try:
        rotate_pdf(input_path, output_path, angle, pages_list)
    except Exception as e:
        flash(f'Rotate failed: {str(e)}')
        return redirect(url_for('index'))
    _schedule_cleanup([input_path, output_path])
    return send_file(output_path, as_attachment=True)


@app.route('/compress-pdf', methods=['POST'])
def route_compress_pdf():
    file = request.files.get('file')
    if not file or not allowed_file(file.filename, ALLOWED_PDF):
        flash('Invalid or missing PDF')
        return redirect(url_for('index'))
    filename = secure_filename(file.filename)
    input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], filename.rsplit('.', 1)[0] + '_compressed.pdf')
    file.save(input_path)
    try:
        compress_pdf(input_path, output_path)
    except Exception as e:
        flash(f'Compress failed: {str(e)}')
        return redirect(url_for('index'))
    _schedule_cleanup([input_path, output_path])
    return send_file(output_path, as_attachment=True)


@app.route('/watermark-pdf', methods=['POST'])
def route_watermark_pdf():
    file = request.files.get('file')
    watermark = request.files.get('watermark')
    if not file or not allowed_file(file.filename, ALLOWED_PDF) or not watermark or not allowed_file(watermark.filename, ALLOWED_PDF):
        flash('Invalid or missing PDF or watermark')
        return redirect(url_for('index'))
    filename = secure_filename(file.filename)
    wmname = secure_filename(watermark.filename)
    input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    wm_path = os.path.join(app.config['UPLOAD_FOLDER'], wmname)
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], filename.rsplit('.', 1)[0] + '_watermarked.pdf')
    file.save(input_path)
    watermark.save(wm_path)
    try:
        watermark_pdf(input_path, wm_path, output_path)
    except Exception as e:
        flash(f'Watermark failed: {str(e)}')
        return redirect(url_for('index'))
    _schedule_cleanup([input_path, wm_path, output_path])
    return send_file(output_path, as_attachment=True)


if __name__ == '__main__':
    debug_mode = os.environ.get("FLASK_ENV", "development") == "development"
    app.run(debug=debug_mode, port=int(os.environ.get("PORT", 5000)))
