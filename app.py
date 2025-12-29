import os
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

# Import your custom modules
from AI import ResearchAssistant
from vector_engine import VectorDBManager

app = Flask(__name__)

# Configurations
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize our logic classes
ai_helper = ResearchAssistant()
vector_db = VectorDBManager()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/")
def index():
    return render_template("index.html")

@app.route('/upload', methods=['POST'])
def upload_pdf():
    """Handles PDF upload, chunking, and indexing."""
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # 1. Process the PDF (Text Extraction -> Chunking -> FAISS Indexing)
        vector_db.process_pdf(filepath)

        # 2. Generate an initial summary using the first few chunks
        # We grab the first 5 chunks to give Gemini a good overview
        summary_docs = vector_db.search(
            "Summary of the main objectives and findings", 
            k=5
        )

        summary_text = "\n".join(
            doc["content"] for doc in summary_docs
        )

        summary = ai_helper.generate_summary(summary_text)


        return jsonify({
            "message": "File processed successfully",
            "summary": summary
        })

    return jsonify({"error": "Invalid file type"}), 400

@app.route('/ask', methods=['POST'])
def ask():
    """Handles the Q&A using RAG."""
    user_query = request.json.get('question')
    
    if not user_query:
        return jsonify({"error": "No question provided"}), 400

    docs = vector_db.search(user_query, k=3)

    context_chunks = [doc["content"] for doc in docs]

    answer = ai_helper.ask_with_context(user_query, context_chunks)

    
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)