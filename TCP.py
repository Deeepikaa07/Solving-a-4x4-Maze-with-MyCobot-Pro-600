import socket

def send_tcp_packet(server_ip, server_port, angles):
    """
    Sends a TCP packet containing the joint angles to the specified server.
    
    Parameters:
        server_ip (str): IP address of the server.
        server_port (int): Port number of the server.
        angles (list): List of joint angles to send in degrees.
    """
    try:
        # Create a TCP socket
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Connect to the server
        client_socket.connect((server_ip, server_port))
        print(f"Connected to {server_ip}:{server_port}")

        for angle_set in angles:
            # Construct the message string in the required format
            message = f"set_angles({', '.join(f'{angle:.4f}' for angle in angle_set)}, 500)"
            
            # Send the message
            client_socket.sendall(message.encode('utf-8'))
            print(f"Sent: {message}")

            # Optionally receive a response (if server sends one)
            response = client_socket.recv(1024).decode('utf-8')
            print(f"Received: {response}")

    except socket.error as e:
        print(f"Error: {e}")

    finally:
        # Close the connection
        client_socket.close()
        print("Connection closed.")

if __name__ == "__main__":
    # Replace with the correct IP and port
    SERVER_IP = "192.168.1.159"
    SERVER_PORT = 5001

    # Define joint angles to send
    joint_angles = [
        
        [0,0,0,0,0,0]
    ]

    # Send the joint angles
    send_tcp_packet(SERVER_IP, SERVER_PORT, joint_angles)
