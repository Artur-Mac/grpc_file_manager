# Sistema Distribuído de Gerenciamento de Arquivos via gRPC

Um sistema cliente-servidor para transferência de arquivos utilizando gRPC (Google Remote Procedure Call), implementado em Python. O projeto permite upload, download e listagem de arquivos com suporte a múltiplos usuários simultâneos, transferência em streaming e identificação personalizada por cliente.

## Sobre o Projeto

Este sistema distribuído implementa um modelo cliente-servidor moderno que permite:
- **Upload de arquivos**: Envie arquivos do cliente para o servidor usando streaming bidirecional
- **Download de arquivos**: Baixe arquivos armazenados no servidor com streaming eficiente
- **Listagem de arquivos**: Visualize todos os arquivos disponíveis no servidor com seus tamanhos
- **Múltiplos usuários**: Suporta múltiplos clientes conectados simultaneamente com identificação única
- **Pastas personalizadas**: Cada usuário possui sua própria pasta de downloads (ex: `downloads_Usuario1/`)

O sistema utiliza gRPC, um framework RPC moderno de alta performance que usa HTTP/2 e Protocol Buffers, oferecendo comunicação eficiente, tipada e com suporte nativo a streaming.

## Tecnologias Utilizadas

- **Python 3.x**
- **gRPC** - Framework RPC de alta performance
- **Protocol Buffers (protobuf)** - Serialização de dados eficiente
- **Threading** - Para suportar múltiplas conexões simultâneas
- **Tkinter** - Para interface gráfica do cliente
- **HTTP/2** - Protocolo de transporte subjacente do gRPC

## Estrutura do Projeto

```
grpc-file-manager/
│
├── protos/
│   └── file_manager.proto      # Definição do serviço gRPC (Protocol Buffers)
│
├── file_manager_pb2.py         # Código Python gerado (mensagens)
├── file_manager_pb2_grpc.py    # Código Python gerado (serviço gRPC)
├── file_manager_pb2.pyi        # Stubs de tipos (opcional)
│
├── server.py                   # Servidor gRPC que gerencia arquivos
├── client_core.py              # Lógica principal do cliente (classe reutilizável)
├── client_cli.py               # Cliente em linha de comando (CLI)
├── client_gui.py               # Cliente com interface gráfica (GUI)
│
├── server_storage/             # Diretório onde o servidor armazena arquivos
├── downloads_<usuario>/        # Pastas de download por usuário
│
└── README.md                   # Este arquivo
```

## Instalação

### Pré-requisitos

- Python 3.7 ou superior instalado
- Sistema operacional: Windows, Linux ou macOS
- pip (gerenciador de pacotes Python)

### Verificar versão do Python

```powershell
python --version
```

### Instalar Dependências

Este projeto requer o gRPC e suas ferramentas. Instale as dependências necessárias:

```powershell
pip install grpcio grpcio-tools
```

**Dependências instaladas:**
- `grpcio` - Biblioteca gRPC para Python
- `grpcio-tools` - Ferramentas para compilar arquivos `.proto`

**Biblioteca padrão utilizada:**
- `tkinter` - Interface gráfica (incluída na maioria das instalações Python)
- `os`, `threading`, `concurrent.futures` - Operações de sistema

### Gerar Código a partir do Protocol Buffer (Opcional)

Se você modificar o arquivo `protos/file_manager.proto`, é necessário regenerar o código Python:

```powershell
python -m grpc_tools.protoc -I./protos --python_out=. --grpc_python_out=. ./protos/file_manager.proto
```

Este comando gera/atualiza:
- `file_manager_pb2.py` - Definições das mensagens
- `file_manager_pb2_grpc.py` - Definições do serviço gRPC

**Nota:** Os arquivos gerados já estão incluídos no repositório, então este passo só é necessário se você alterar o `.proto`.

## Como Executar

### 1. Iniciar o Servidor

Primeiro, inicie o servidor gRPC que ficará escutando conexões na porta 50051:

```powershell
python server.py
```

Você verá a mensagem:
```
Servidor rodando na porta 50051...
```

O servidor criará automaticamente o diretório `server_storage/` para armazenar os arquivos recebidos.

### 2. Executar o Cliente

Você pode escolher entre duas interfaces:

#### Opção A: Cliente em Linha de Comando (CLI)

```powershell
python client_cli.py
```

Ao iniciar, você será solicitado a digitar seu nome de usuário:
```
=== SISTEMA DE ARQUIVOS gRPC (TERMINAL) ===
Digite seu nome de usuário: Felipe
Conectando ao servidor...
Conectado! Seus downloads irão para: ./downloads_Felipe/
```

#### Opção B: Cliente com Interface Gráfica (GUI)

```powershell
python client_gui.py
```

Na interface gráfica:
1. Digite seu nome de usuário no campo "Seu Nome"
2. Clique em "Entrar e Conectar"
3. Use os botões para interagir com o servidor

## Comandos Disponíveis

### Cliente CLI (`client_cli.py`)

Após iniciar o cliente, você verá um menu interativo:

```
--- MENU ---
1. Listar Arquivos
2. Upload
3. Download
4. Sair
```

#### **1. Listar Arquivos**
Exibe todos os arquivos disponíveis no servidor com seus tamanhos.
```
Opção: 1

Arquivos no Servidor:
- documento.txt (1024 bytes)
- imagem.png (251238 bytes)
- video.mp4 (15987456 bytes)
```

#### **2. Upload**
Envia um arquivo do seu computador para o servidor.
```
Opção: 2
Caminho do arquivo: C:\Users\Usuario\documento.txt
Enviando...
Status: Upload concluído com sucesso!
```

#### **3. Download**
Baixa um arquivo do servidor para sua pasta `downloads_<usuario>/`.
```
Opção: 3
Nome do arquivo para baixar: documento.txt
Baixando...
Sucesso! Salvo em: downloads_Felipe/documento.txt
```

#### **4. Sair**
Encerra o cliente.
```
Opção: 4
Saindo...
```

### Cliente GUI (`client_gui.py`)

A interface gráfica oferece:
- **Campo "Seu Nome"** - Digite seu nome de usuário (ex: Usuario1, Felipe)
- **Botão "Entrar e Conectar"** - Estabelece conexão com o servidor gRPC
- **Botão "Atualizar"** - Atualiza a lista de arquivos remotos
- **Botão "Baixar"** - Baixa o arquivo selecionado da lista
- **Botão "Upload"** - Abre diálogo para selecionar arquivo a enviar
- **Log de Operações** - Mostra o histórico de ações realizadas em tempo real

## Configuração

### Alterar Host e Porta

Por padrão, o sistema usa:
- **Porta do Servidor**: `50051`
- **Host do Cliente**: `localhost`

Para alterar essas configurações, edite os arquivos:

**server.py:**
```python
def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    file_manager_pb2_grpc.add_FileServiceServicer_to_server(FileService(), server)
    server.add_insecure_port('[::]:50051')  # Altere aqui
```

**client_core.py:**
```python
def connect(self, host='localhost', port='50051'):  # Altere os valores padrão
    self.channel = grpc.insecure_channel(f'{host}:{port}')
```

### Tamanho dos Chunks

O tamanho dos chunks para transferência pode ser ajustado:
```python
CHUNK_SIZE = 1024 * 64  
```

Valores maiores aumentam velocidade mas consomem mais memória. Valores menores são mais seguros em redes instáveis.

### Número Máximo de Workers

O servidor pode processar múltiplas requisições simultaneamente. Ajuste conforme necessário:
```python
server = grpc.server(futures.ThreadPoolExecutor(max_workers=10)) 
```

### Diretório de Armazenamento

Por padrão, o servidor armazena arquivos em `./server_storage`. Para alterar:
```python
STORAGE_DIR = './server_storage' 
```

## Funcionamento do Sistema

### Arquitetura gRPC

O gRPC utiliza uma arquitetura cliente-servidor moderna baseada em:
- **HTTP/2**: Protocolo de transporte multiplexado
- **Protocol Buffers**: Serialização binária eficiente
- **Tipagem forte**: Contratos de API bem definidos
- **Streaming**: Suporte nativo a transferência de dados em fluxo

### Definição do Serviço (Protocol Buffers)

O arquivo `protos/file_manager.proto` define o contrato de comunicação:

```protobuf
service FileService {
  rpc UploadFile (stream UploadRequest) returns (UploadStatus);
  rpc DownloadFile (DownloadRequest) returns (stream FileChunk);
  rpc ListFiles (EmptyRequest) returns (FileList);
}
```

**Três operações RPC:**
1. **UploadFile** - Streaming cliente → servidor (upload)
2. **DownloadFile** - Streaming servidor → cliente (download)
3. **ListFiles** - Unário simples (requisição/resposta única)

### Fluxo de Upload (Client Streaming)

1. Cliente abre stream com servidor
2. Cliente envia primeira mensagem com metadados: `FileMetadata(name, size)`
3. Cliente envia múltiplas mensagens com chunks: `UploadRequest(content=bytes)`
4. Servidor recebe e grava dados incrementalmente
5. Quando stream termina, servidor responde: `UploadStatus(message, success)`

```
Cliente                           Servidor
  |                                  |
  |----[Metadata: file.txt 100KB]-->|
  |----[Chunk 1: 64KB]-------------->| (grava)
  |----[Chunk 2: 36KB]-------------->| (grava)
  |                                  |
  |<---[UploadStatus: Success]-------|
```

**Vantagens:**
- Arquivos grandes não sobrecarregam memória
- Transferência progressiva e eficiente
- Servidor pode processar enquanto recebe

### Fluxo de Download (Server Streaming)

1. Cliente envia requisição: `DownloadRequest(filename)`
2. Servidor verifica existência do arquivo
3. Servidor abre stream e envia múltiplos chunks: `FileChunk(content)`
4. Cliente recebe e grava dados incrementalmente
5. Stream termina quando arquivo completo é enviado

```
Cliente                           Servidor
  |                                  |
  |----[DownloadRequest: file.txt]->| (verifica)
  |                                  |
  |<---[FileChunk 1: 64KB]-----------|
  |<---[FileChunk 2: 64KB]-----------|
  |<---[FileChunk 3: 36KB]-----------|
  |                                  |
```

**Vantagens:**
- Cliente não precisa carregar arquivo inteiro na memória
- Servidor pode enviar enquanto lê do disco
- Eficiente para arquivos de qualquer tamanho

### Fluxo de Listagem (Unary RPC)

1. Cliente envia: `EmptyRequest()`
2. Servidor varre diretório `server_storage/`
3. Servidor coleta lista de arquivos com metadados
4. Servidor retorna: `FileList(files=[FileMetadata(...), ...])`
5. Cliente processa e exibe

```
Cliente                           Servidor
  |                                  |
  |----[EmptyRequest]--------------->| (varre disco)
  |                                  |
  |<---[FileList]--------------------| 
  |    - file1.txt (1024 bytes)     |
  |    - file2.png (5120 bytes)     |
```

### Suporte a Múltiplos Usuários

O sistema implementa identificação por usuário:
- Cada cliente fornece um nome de usuário ao conectar
- O cliente cria pasta `downloads_<usuario>/` automaticamente
- Downloads são isolados por usuário
- Servidor suporta múltiplas conexões simultâneas via ThreadPoolExecutor

```
server_storage/           # Compartilhado (todos os arquivos)
downloads_Felipe/         # Apenas downloads do Felipe
downloads_Maria/          # Apenas downloads da Maria
downloads_Usuario1/       # Apenas downloads do Usuario1
```

### HTTP/2 e Multiplexação

gRPC usa HTTP/2, oferecendo:
- **Multiplexação**: Múltiplas requisições na mesma conexão
- **Compressão de cabeçalhos**: Menos overhead
- **Controle de fluxo**: Evita sobrecarga de buffer
- **Server push**: Servidor pode iniciar envios (não usado neste projeto)

## Características de Segurança

- **Validação de nomes de arquivo**: Uso de `os.path.basename()` para evitar path traversal
- **Verificação de existência**: Servidor valida arquivos antes de download
- **Tratamento de exceções**: Sistema resiliente a erros de rede e disco
- **Isolamento de usuários**: Cada usuário possui pasta separada de downloads
- **gRPC Status Codes**: Erros comunicados com códigos padronizados (NOT_FOUND, etc.)
- **Timeouts configuráveis**: Cliente pode definir timeout de conexão

**Nota de Segurança:** Este projeto usa `insecure_channel` (sem TLS/SSL) para fins educacionais. Em produção, use `secure_channel` com certificados.

## Características Técnicas

### Vantagens do gRPC

- **Alta performance**: Protocol Buffers são mais rápidos que JSON/XML
- **Contratos tipados**: `.proto` define API clara e versionável
- **Streaming bidirecional**: Suporte nativo a transferências complexas
- **Multiplataforma**: Clientes podem ser escritos em diversas linguagens
- **Ferramentas**: Geração automática de código para cliente e servidor

### Protocol Buffers vs JSON

| Característica | Protocol Buffers | JSON |
|---------------|------------------|------|
| Tamanho | Menor (binário) | Maior (texto) |
| Velocidade | Mais rápido | Mais lento |
| Legibilidade | Não legível | Legível |
| Tipagem | Forte | Fraca |
| Versionamento | Suporte nativo | Manual |

### Threading e Concorrência

- **Servidor**: ThreadPoolExecutor com 10 workers
- **Cliente GUI**: Threads daemon para operações não-bloqueantes
- **Cliente CLI**: Operações síncronas (mais simples)

## Exemplos de Uso

### Exemplo 1: Upload de arquivo via CLI

```
--- MENU ---
1. Listar Arquivos
2. Upload
3. Download
4. Sair

Opção: 2
Caminho do arquivo: C:\Users\Felipe\documento.pdf
Enviando...
Status: Upload concluído com sucesso!
```

### Exemplo 2: Listar e baixar via CLI

```
Opção: 1

Arquivos no Servidor:
- documento.pdf (245760 bytes)
- foto.jpg (1048576 bytes)
- apresentacao.pptx (3145728 bytes)

Opção: 3
Nome do arquivo para baixar: foto.jpg
Baixando...
Sucesso! Salvo em: downloads_Felipe/foto.jpg
```

### Exemplo 3: Múltiplos clientes simultâneos

Abra múltiplos terminais:

**Terminal 1 - Servidor:**
```powershell
python server.py
# Servidor rodando na porta 50051...
```

**Terminal 2 - Cliente Felipe (CLI):**
```powershell
python client_cli.py
# Digite seu nome de usuário: Felipe
# Opção: 2 (Upload arquivo1.txt)
```

**Terminal 3 - Cliente Maria (CLI):**
```powershell
python client_cli.py
# Digite seu nome de usuário: Maria
# Opção: 3 (Download arquivo1.txt)
```

**Terminal 4 - Cliente João (GUI):**
```powershell
python client_gui.py
# Interface gráfica: João faz upload de arquivo2.png
```

Todos os clientes operam simultaneamente sem conflitos. Cada um tem sua própria pasta de downloads.

### Exemplo 4: Uso da GUI

1. Execute `python client_gui.py`
2. Digite seu nome no campo "Seu Nome"
3. Clique "Entrar e Conectar"
4. Veja status mudar para "Conectado como: {seu nome}" (verde)
5. Clique "Atualizar" para ver lista de arquivos
6. Selecione um arquivo e clique "Baixar"
7. Janela de confirmação mostra onde foi salvo
8. Clique "Upload" para enviar novo arquivo

## Solução de Problemas

### Erro: "ModuleNotFoundError: No module named 'grpc'"
- Execute: `pip install grpcio grpcio-tools`
- Verifique se está usando o Python correto: `python -m pip install grpcio`

### Erro: "failed to connect to all addresses"
- Verifique se o servidor está rodando
- Confirme a porta correta (padrão: 50051)
- Teste conectividade: `telnet localhost 50051`
- Verifique firewall bloqueando a porta

### Erro: "StatusCode.NOT_FOUND"
- Arquivo solicitado não existe no servidor
- Liste arquivos disponíveis primeiro (opção 1 no CLI)
- Verifique nome exato do arquivo (case-sensitive)

### Erro: "No module named 'file_manager_pb2'"
- Os arquivos gerados não foram criados ou estão em local errado
- Regenere com: `python -m grpc_tools.protoc -I./protos --python_out=. --grpc_python_out=. ./protos/file_manager.proto`
- Certifique-se de estar no diretório raiz do projeto

### GUI não abre ou erro com Tkinter
- **Windows**: Tkinter já vem com Python
- **Linux**: `sudo apt-get install python3-tk`
- **macOS**: Tkinter já vem com Python

### Servidor não aceita conexões externas
- Por padrão, usa `[::]` (aceita todas as interfaces)
- Verifique firewall do sistema operacional
- Em produção, configure firewall para permitir porta 50051

### Upload/Download muito lento
- Ajuste `CHUNK_SIZE` (padrão: 64KB)
- Valores maiores (256KB, 512KB) aumentam velocidade
- Verifique limitações de rede ou disco

### Arquivo corrompido após transferência
- gRPC garante integridade dos dados automaticamente
- Se problema persistir, adicione checksum/hash na mensagem
- Verifique espaço em disco disponível

## Comparação: gRPC vs UDP (Projeto Anterior)

| Aspecto | gRPC | UDP Custom |
|---------|------|------------|
| Complexidade | Baixa (framework pronto) | Alta (implementação manual) |
| Confiabilidade | Automática (HTTP/2) | Manual (Stop-and-Wait) |
| Performance | Alta | Pode ser alta |
| Portabilidade | Multiplataforma | Requer adaptações |
| Manutenção | Fácil | Trabalhosa |
| Streaming | Nativo | Manual |
| Tipagem | Forte (protobuf) | Manual (strings) |

## Comparação: gRPC vs REST (RESTful Services)

### Principais Diferenças

| Característica | gRPC | REST/HTTP |
|---------------|------|-----------|
| **Protocolo** | HTTP/2 | HTTP/1.1 (geralmente) |
| **Formato de Dados** | Protocol Buffers (binário) | JSON/XML (texto) |
| **Performance** | Mais rápido (~5-10x) | Mais lento |
| **Streaming** | Nativo (bidirecional) | Chunked transfer ou WebSockets |
| **Contratos** | `.proto` (fortemente tipado) | OpenAPI/Swagger (opcional) |
| **Debugging** | Mais difícil (binário) | Mais fácil (texto legível) |
| **Compatibilidade** | Requer biblioteca | Universal (browsers nativos) |
| **Cache** | Limitado | Excelente (HTTP cache) |
| **Geração de Código** | Automática | Manual ou ferramentas extras |

### Quando Usar Cada Um

**Use gRPC quando:**
- Transferência de arquivos grandes (streaming eficiente)
- Comunicação entre microsserviços internos
- Performance é crítica (baixa latência, menor payload)
- Múltiplas linguagens (geração automática de clientes)

**Use REST quando:**
- API pública acessada por browsers
- Integração com sistemas legados
- Cache HTTP intensivo (CDN, proxies)
- Desenvolvimento rápido e prototipação

### Por que este projeto usa gRPC?

1. **Streaming nativo** - Arquivos grandes não sobrecarregam memória
2. **Performance superior** - Protocol Buffers são mais eficientes que JSON
3. **Tipagem forte** - Contrato `.proto` previne erros de integração
4. **HTTP/2 multiplexing** - Suporta múltiplos usuários eficientemente

Para gerenciamento de arquivos **interno** ou **entre microsserviços**, gRPC é superior. Para **APIs públicas** ou sistemas legados, REST é mais adequado.

## Licença

Este projeto foi desenvolvido para fins educacionais como parte de um trabalho acadêmico sobre sistemas distribuídos e comunicação entre processos.

## Autores

Desenvolvido como trabalho acadêmico demonstrando:
- Implementação de gRPC em Python
- Protocol Buffers para serialização de dados
- Streaming bidirecional para transferência de arquivos
- Arquitetura cliente-servidor com ThreadPoolExecutor
- Interface CLI e GUI para aplicações distribuídas
- Suporte a múltiplos usuários simultâneos
