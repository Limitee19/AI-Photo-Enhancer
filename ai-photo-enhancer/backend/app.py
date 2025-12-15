import os
from flask import Flask, render_template

def create_app():
    app = Flask(__name__, 
                template_folder='templates',
                static_folder='../frontend')  # Adjust static folder to point to frontend dir
    
    # Configuration
    app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'uploads')
    app.config['RESULT_FOLDER'] = os.path.join(os.getcwd(), 'results')
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload
    
    # Ensure directories exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['RESULT_FOLDER'], exist_ok=True)

    # Register Blueprints
    from routes.enhance import enhance_bp
    app.register_blueprint(enhance_bp)

    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/result')
    def result():
        from flask import request
        original_url = request.args.get('original')
        result_url = request.args.get('result')
        return render_template('result.html', original=original_url, result=result_url)

    return app

if __name__ == '__main__':
    app = create_app()
    print("Starting AI Photo Enhancer...")
    app.run(host='0.0.0.0', port=5000, debug=True)
