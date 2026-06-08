#lists stores multiple values in one varbale
# [] is imp

servers = ["web1", "web2", "web3"]  #0,1,2,3...
print(servers[0])
print(servers[2])

#looping through the list

for server in servers:
    print(server)

#server append 

servers = []
servers.append("web01")
servers.append("web02")

print(servers[1])

servers.append("web03")
print(servers)

#length of list

print(len(servers))

#remove()

servers.remove("web01")
print(servers)

#overall

serverslist = ["web01", "web02", "db01"]

print("First Server:", serverslist[0])

print("Total Servers:", len(serverslist))

serverslist.remove("web02")

print(serverslist)