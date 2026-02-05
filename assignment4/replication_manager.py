import random
import time
from typing import List, Dict, Optional

class FileReplica:
    def __init__(self, file_id, node_name, version, data):
        self.file_id = file_id
        self.node_name = node_name
        self.version = version
        self.data = data
        self.last_updated = time.time()
        
    def __repr__(self):
        return f"Replica({self.file_id}@{self.node_name}, v{self.version})"


class AccessToken:
    def __init__(self, user_id, permissions, resources, ttl=3600):
        self.user_id = user_id
        self.permissions = permissions
        self.resources = resources
        self.created_at = time.time()
        self.ttl = ttl
        
    def is_valid(self):
        return (time.time() - self.created_at) < self.ttl
    
    def has_permission(self, operation, resource):
        if not self.is_valid():
            return False
        if operation not in self.permissions:
            return False
        # Simple pattern matching
        for allowed_resource in self.resources:
            if resource.startswith(allowed_resource.rstrip('*')):
                return True
        return False


class ReplicationManager:
    def __init__(self, replication_factor=3):
        self.replication_factor = replication_factor
        self.replicas: Dict[str, List[FileReplica]] = {}
        self.write_quorum = (replication_factor // 2) + 1
        self.read_quorum = (replication_factor // 2) + 1
        self.access_tokens: Dict[str, AccessToken] = {}
        
    def create_file(self, file_id, data, nodes):
        """Create a file with replicas across nodes"""
        if len(nodes) < self.replication_factor:
            print(f"⚠️  Warning: Only {len(nodes)} nodes available, "
                  f"need {self.replication_factor} for full replication")
            
        # Select nodes for replication (prefer diverse locations)
        selected_nodes = self._select_replica_nodes(nodes, self.replication_factor)
        
        print(f"\n[ReplicationManager] Creating file: {file_id}")
        print(f"Replication factor: {self.replication_factor}")
        print(f"Selected nodes: {[n.name for n in selected_nodes]}")
        
        self.replicas[file_id] = []
        version = 1
        
        for node in selected_nodes:
            replica = FileReplica(file_id, node.name, version, data)
            self.replicas[file_id].append(replica)
            print(f"  ✓ Replica created on {node.name}")
            
        return True
    
    def quorum_write(self, file_id, data, user_token=None):
        """Write to file using quorum consensus"""
        # Check access control
        if user_token and not user_token.has_permission('WRITE', f'/files/{file_id}'):
            print(f"❌ Access denied: User {user_token.user_id} cannot write to {file_id}")
            return False
            
        if file_id not in self.replicas:
            print(f"❌ File {file_id} not found")
            return False
            
        print(f"\n[QuorumWrite] File: {file_id}")
        print(f"Write quorum: {self.write_quorum}/{self.replication_factor}")
        
        # Increment version
        new_version = max(r.version for r in self.replicas[file_id]) + 1
        
        # Attempt to write to all replicas
        successful_writes = 0
        failed_nodes = []
        
        for replica in self.replicas[file_id]:
            # Simulate write (with possible failure)
            if random.random() < 0.9:  # 90% success rate
                replica.data = data
                replica.version = new_version
                replica.last_updated = time.time()
                successful_writes += 1
                print(f"  ✓ Write successful: {replica.node_name} (v{new_version})")
            else:
                failed_nodes.append(replica.node_name)
                print(f"  ✗ Write failed: {replica.node_name}")
                
        # Check if quorum reached
        if successful_writes >= self.write_quorum:
            print(f"\n✓ Write committed (quorum: {successful_writes}/{self.replication_factor})")
            
            # Asynchronously repair failed replicas
            if failed_nodes:
                print(f"⚠️  Will repair replicas on: {failed_nodes}")
                
            return True
        else:
            print(f"\n❌ Write failed (only {successful_writes}/{self.write_quorum} succeeded)")
            return False
    
    def quorum_read(self, file_id, user_token=None):
        """Read file using quorum consensus"""
        # Check access control
        if user_token and not user_token.has_permission('READ', f'/files/{file_id}'):
            print(f"❌ Access denied: User {user_token.user_id} cannot read {file_id}")
            return None
            
        if file_id not in self.replicas:
            print(f"❌ File {file_id} not found")
            return None
            
        print(f"\n[QuorumRead] File: {file_id}")
        print(f"Read quorum: {self.read_quorum}/{self.replication_factor}")
        
        # Read from replicas
        responses = []
        for replica in self.replicas[file_id]:
            # Simulate read (with possible failure)
            if random.random() < 0.95:  # 95% success rate
                responses.append(replica)
                print(f"  ✓ Read successful: {replica.node_name} (v{replica.version})")
            else:
                print(f"  ✗ Read failed: {replica.node_name}")
                
        # Check if quorum reached
        if len(responses) >= self.read_quorum:
            # Return most recent version
            latest_replica = max(responses, key=lambda r: r.version)
            print(f"\n✓ Read successful (quorum: {len(responses)}/{self.replication_factor})")
            print(f"Returning version {latest_replica.version} from {latest_replica.node_name}")
            return latest_replica.data
        else:
            print(f"\n❌ Read failed (only {len(responses)}/{self.read_quorum} succeeded)")
            return None
    
    def _select_replica_nodes(self, nodes, count):
        """Select diverse nodes for replication"""
        # Prefer nodes from different types (Edge, Core, Cloud)
        edge_nodes = [n for n in nodes if 'Edge' in n.name]
        core_nodes = [n for n in nodes if 'Core' in n.name]
        cloud_nodes = [n for n in nodes if 'Cloud' in n.name]
        
        selected = []
        
        # Pick one from each category if possible
        if edge_nodes and len(selected) < count:
            selected.append(random.choice(edge_nodes))
        if core_nodes and len(selected) < count:
            selected.append(random.choice(core_nodes))
        if cloud_nodes and len(selected) < count:
            selected.append(random.choice(cloud_nodes))
            
        # Fill remaining slots
        remaining = [n for n in nodes if n not in selected]
        while len(selected) < count and remaining:
            selected.append(remaining.pop(0))
            
        return selected[:count]
    
    def check_consistency(self, file_id):
        """Check consistency across replicas"""
        if file_id not in self.replicas:
            return True
            
        versions = [r.version for r in self.replicas[file_id]]
        data_hashes = [hash(str(r.data)) for r in self.replicas[file_id]]
        
        is_consistent = len(set(versions)) == 1 and len(set(data_hashes)) == 1
        
        print(f"\n[ConsistencyCheck] File: {file_id}")
        print(f"Versions: {versions}")
        print(f"Consistent: {'✓ Yes' if is_consistent else '✗ No'}")
        
        return is_consistent
    
    def repair_replica(self, file_id, target_node):
        """Repair a stale or failed replica"""
        if file_id not in self.replicas:
            return False
            
        # Find most recent version
        latest_replica = max(self.replicas[file_id], key=lambda r: r.version)
        
        # Find target replica
        target_replica = next((r for r in self.replicas[file_id] 
                              if r.node_name == target_node), None)
        
        if not target_replica:
            print(f"❌ Replica not found on {target_node}")
            return False
            
        print(f"\n[ReplicaRepair] File: {file_id}")
        print(f"Repairing: {target_node}")
        print(f"Source: {latest_replica.node_name} (v{latest_replica.version})")
        
        # Copy data
        target_replica.data = latest_replica.data
        target_replica.version = latest_replica.version
        target_replica.last_updated = time.time()
        
        print(f"✓ Repair complete")
        return True
    
    def create_access_token(self, user_id, permissions, resources, ttl=3600):
        """Create an access token for a user"""
        token = AccessToken(user_id, permissions, resources, ttl)
        token_id = f"{user_id}_{int(time.time())}"
        self.access_tokens[token_id] = token
        
        print(f"\n[AccessControl] Token created for {user_id}")
        print(f"Permissions: {permissions}")
        print(f"Resources: {resources}")
        print(f"TTL: {ttl}s")
        
        return token
    
    def display_status(self):
        """Display replication status"""
        print("\n" + "="*60)
        print("REPLICATION STATUS")
        print("="*60)
        
        for file_id, replicas in self.replicas.items():
            print(f"\nFile: {file_id}")
            print(f"Replicas: {len(replicas)}/{self.replication_factor}")
            for replica in replicas:
                age = time.time() - replica.last_updated
                print(f"  • {replica.node_name}: v{replica.version} "
                      f"(updated {age:.1f}s ago)")