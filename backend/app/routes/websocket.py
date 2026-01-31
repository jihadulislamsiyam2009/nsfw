import socketio

sio = socketio.AsyncServer(async_mode='asgi', cors_allowed_origins='*')
socket_app = socketio.ASGIApp(sio)

@sio.event
async def connect(sid, environ):
    print(f"Client connected: {sid}")

@sio.event
async def disconnect(sid):
    print(f"Client disconnected: {sid}")

@sio.event
async def join_project(sid, project_id):
    sio.enter_room(sid, f"project_{project_id}")
    print(f"Client {sid} joined project {project_id}")

@sio.event
async def leave_project(sid, project_id):
    sio.leave_room(sid, f"project_{project_id}")
    print(f"Client {sid} left project {project_id}")

@sio.event
async def code_change(sid, data):
    project_id = data.get('project_id')
    file_id = data.get('file_id')
    changes = data.get('changes')
    
    # Broadcast changes to other clients in the same project room
    await sio.emit('code_change', {
        'file_id': file_id,
        'changes': changes,
        'user_sid': sid
    }, room=f"project_{project_id}", skip_sid=sid)

@sio.event
async def cursor_move(sid, data):
    project_id = data.get('project_id')
    cursor = data.get('cursor')
    
    await sio.emit('cursor_move', {
        'user_sid': sid,
        'cursor': cursor
    }, room=f"project_{project_id}", skip_sid=sid)
