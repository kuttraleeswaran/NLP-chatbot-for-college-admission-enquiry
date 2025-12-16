content = '';indx_value = '';data_content = ''
def get_index_value():
    global content
    global indx_value
    #print (content)
    #indx_value = []
    #for i in range(len(content)):
    #    if "mRNA transcript" in content[i] and "NM_" in content[i]:
    #        indx_value.append(i)
    #print (indx_value)
    indx_value = [i for i in range(len(content)) if "mRNA transcript" in content[i] and "NM_" in content[i]]
    
def read_file():
    global content
    f = open(r"C:\Users\kuttr\Documents\Data science class\Class Work\tp53.txt","r")
    content = f.readlines()
    f.close()

def get_data():
    global data_content
    #print (data_content)
    #print ("")

def get_data_content():
    global indx_value
    global content
    global data_content
    for i in range(len(indx_value)):
        if i != len(indx_value) - 1:
            st,ed = indx_value[i], indx_value[i+1]
            data_content = content[st:ed]
            get_data()
            #print (data_content)
            #print ("")
        else:
            st = indx_value[i]
            data_content = content[st:]
            get_data()
            #print (data_content)
            #print ("")
    

if __name__ == "__main__":
    #print (content)
    #print(gene_symbol)
    #gene_id = content[1].strip().split(",")[0].split(":")[1].strip()
    #print (gene_id)
    #print (gene_symbol,gene_id)
    read_file()
    gene_symbol,gene_id = content[0].strip().split(" ")[0],content[1].strip().split(",")[0].split(":")[1].strip()
    get_index_value()
    get_data_content()