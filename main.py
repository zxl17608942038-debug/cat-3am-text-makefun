import os
ENTRY='3:04am. The hallway is empty, the bowl is empty, and I have questions about your priorities. Come home. — Management'
os.makedirs("/output",exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(ENTRY+"\n")
