from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory storage for users
users = {}  # key: user_id, value: user info dictionary
next_id = 1  # auto-increment user ID

# Endpoint to get all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)

# Endpoint to get a specific user by ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user:
        return jsonify(user)
    return jsonify({'error': 'User not found'}), 404

# Endpoint to create a new user
@app.route('/users', methods=['POST'])
def create_user():
    global next_id
    data = request.get_json()
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({'error': 'Invalid input'}), 400
    
    user = {
        'id': next_id,
        'name': data['name'],
        'email': data['email']
    }
    users[next_id] = user
    next_id += 1
    return jsonify(user), 201

# Endpoint to update an existing user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    user = users.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    user['name'] = data.get('name', user['name'])
    user['email'] = data.get('email', user['email'])
    users[user_id] = user
    return jsonify(user)

# Endpoint to delete a user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id in users:
        del users[user_id]
        return jsonify({'message': 'User deleted'})
    return jsonify({'error': 'User not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)
