import grpc
from concurrent import futures
import os
import file_manager_pb2
import file_manager_pb2_grpc

CHUNK_SIZE = 1024 * 64 
STORAGE_DIR = './server_storage'

if not os.path.exists(STORAGE_DIR):
    os.makedirs(STORAGE_DIR)

class FileService(file_manager_pb2_grpc.FileServiceServicer):
    def UploadFile(self, request_iterator, context):
        filename = ""
        filepath = ""
        
        for request in request_iterator:
            if request.metadata.name:
                filename = request.metadata.name
                filepath = os.path.join(STORAGE_DIR, filename)
                with open(filepath, 'wb') as f:
                    pass 
                print(f"Recebendo arquivo: {filename}")
            
            elif request.content:
                with open(filepath, 'ab') as f:
                    f.write(request.content)
        
        return file_manager_pb2.UploadStatus(message="Upload concluído com sucesso!", success=True)

    def DownloadFile(self, request, context):
        filename = request.filename
        filepath = os.path.join(STORAGE_DIR, filename)

        if not os.path.exists(filepath):
            context.abort(grpc.StatusCode.NOT_FOUND, "Arquivo não encontrado")

        print(f"Enviando arquivo: {filename}")

        with open(filepath, 'rb') as f:
            while True:
                chunk = f.read(CHUNK_SIZE)
                if not chunk:
                    break
                yield file_manager_pb2.FileChunk(content=chunk)

    def ListFiles(self, request, context):
        files_list = []
        for f in os.listdir(STORAGE_DIR):
            path = os.path.join(STORAGE_DIR, f)
            if os.path.isfile(path):
                size = os.path.getsize(path)
                files_list.append(file_manager_pb2.FileMetadata(name=f, size=size))
        
        return file_manager_pb2.FileList(files=files_list)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    file_manager_pb2_grpc.add_FileServiceServicer_to_server(FileService(), server)
    server.add_insecure_port('[::]:50051')
    print("Servidor rodando na porta 50051...")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()