from qiskit import QuantumCircuit
qc =  QuantumCircuit(2) # creating a circuit to 2 quits which are "0" before applying any gate!
qc.h(1) #hadamard gate to 1nd qbit
qc.h(0) #hadamard gate to 1nd qbit
qc.measure_all()
print(qc)
  #----------------------------------#
from qiskit.primitives import StatevectorSampler
qc.measure_all()
sampler = StatevectorSampler() # sampler si a varible and we are using class StatevectorSampler from mod qiskit 
result = sampler.run([qc],shots=10000000).result() # whiling running we'll pass the with run and  the qc variable and shoots like number of times to  run 
print(result[0].data.meas.get_counts())

# output is {'01': 2500711, '11': 2498270, '00': 2498135, '10': 2502884} values may chng