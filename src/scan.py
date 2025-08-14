import socket, threading, queue, os
target = "127.0.0.1"
ports = range(1,1025)
q = queue.Queue()
for p in ports: q.put(p)
open_ports = []; lock = threading.Lock()
os.makedirs("outputs", exist_ok=True)
def worker():
    while not q.empty():
        p = q.get()
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM); s.settimeout(0.2)
        try:
            s.connect((target, p)); 
            with lock: open_ports.append(p)
        except: pass
        finally: s.close(); q.task_done()
threads = [threading.Thread(target=worker) for _ in range(100)]
[t.start() for t in threads]; q.join()
open_ports.sort()
open("outputs/open_ports.txt","w").write("\n".join(map(str, open_ports)))
print(f"✅ Ports ouverts: {open_ports[:10]}{'...' if len(open_ports)>10 else ''}")