import numpy as np
from tensorflow import keras
from keras.models import sequential
from keras.layers import dense
x=np.array([
    [0,0],
    [0,1],
    [1,0],
    [1,1]],dtype='float32')
y=np.array([
    [0],
    [1],
    [1],
    [0]], dtype='float32')
model=sequential()
model.add(dense(2,input_dim=2,activation='tanh'))
model.add(dense(1,activation='sigmoid'))
model.compile(loss='binary_crossentropy',optimizer='adam',metrics=['accuracy'])
model.fit(x,y,epochs=10000,verbose=0)
print("predictions for xor inputs:")
predictions=model.predict(x)
rounded_predictions=np.round(prediction)
print(rounded_predictions)
accuracy=model.evaluate(x,y,verbose=0)
print(f"\naccuracy':{accuracy*100:.2f}%")
  
