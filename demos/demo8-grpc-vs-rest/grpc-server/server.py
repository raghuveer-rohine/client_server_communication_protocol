"""
gRPC Server — serves the same user data as the REST server,
but using Protobuf binary serialization over HTTP/2.
"""
import grpc
from concurrent import futures
import user_pb2
import user_pb2_grpc

USERS = {
    1: {"id": 1, "name": "Raghu", "email": "raghu@example.com", "role": "Senior Engineer", "department": "Backend"},
    2: {"id": 2, "name": "Priya", "email": "priya@example.com", "role": "Engineering Manager", "department": "Backend"},
}

class UserServiceServicer(user_pb2_grpc.UserServiceServicer):
    def GetUser(self, request, context):
        user = USERS.get(request.id)
        if not user:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("User not found")
            return user_pb2.UserResponse()
        return user_pb2.UserResponse(
            id=user["id"],
            name=user["name"],
            email=user["email"],
            role=user["role"],
            department=user["department"],
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserServiceServicer(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("[gRPC SERVER] Running on port 50051", flush=True)
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
