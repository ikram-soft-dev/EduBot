from flask import Blueprint, request, jsonify, session
from src.services.chat_service import chat_service
from src.services.history_service import history_service
import uuid

chat_bp = Blueprint('chat', __name__, url_prefix='/api')

@chat_bp.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        message = data.get('message', '').strip()
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        session_id = session.get('session_id')
        if not session_id:
            session_id = str(uuid.uuid4())
            session['session_id'] = session_id
        
        response = chat_service.chat(message, session_id)
        
        # Save to history
        messages = history_service.get_session_messages(session_id)
        messages.extend([
            {'role': 'user', 'content': message, 'timestamp': str(uuid.uuid4())},
            {'role': 'assistant', 'content': response, 'timestamp': str(uuid.uuid4())}
        ])
        
        title = message[:50] + '...' if len(message) > 50 else message
        history_service.save_session(session_id, title, messages)
        
        return jsonify({'response': response, 'session_id': session_id})
    
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500

@chat_bp.route('/new-session', methods=['POST'])
def new_session():
    session_id = str(uuid.uuid4())
    session['session_id'] = session_id
    return jsonify({'session_id': session_id})

@chat_bp.route('/history', methods=['GET'])
def get_history():
    sessions = history_service.get_session_list()
    return jsonify({'sessions': sessions})

@chat_bp.route('/history/<session_id>', methods=['GET'])
def get_session(session_id):
    messages = history_service.get_session_messages(session_id)
    session['session_id'] = session_id
    return jsonify({'messages': messages})

@chat_bp.route('/history/<session_id>', methods=['DELETE'])
def delete_session(session_id):
    history_service.delete_session(session_id)
    return jsonify({'success': True})