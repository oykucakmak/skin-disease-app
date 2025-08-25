import React, {useState} from 'react';
import {
  SafeAreaView,
  StyleSheet,
  Text,
  TouchableOpacity,
  View,
  Image,
  ActivityIndicator,
} from 'react-native';
import {launchCamera, launchImageLibrary} from 'react-native-image-picker';
import {check, PERMISSIONS, request, RESULTS} from 'react-native-permissions';

const App = () => {
  const [selectedImage, setSelectedImage] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleImageSelection = async () => {
    try {
      setLoading(true);
      
      // Kamera izni kontrolü
      const cameraPermission = await check(PERMISSIONS.ANDROID.CAMERA);
      if (cameraPermission === RESULTS.DENIED) {
        await request(PERMISSIONS.ANDROID.CAMERA);
      }

      const result = await launchImageLibrary({
        mediaType: 'photo',
        quality: 1,
      });

      if (!result.didCancel && result.assets && result.assets[0]) {
        setSelectedImage(result.assets[0].uri);
      }
    } catch (error) {
      console.error('Error selecting image:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.content}>
        <Text style={styles.title}>Cilt Analizi Uygulaması</Text>
        
        <Text style={styles.instruction}>
          Cildinizin net ve iyi aydınlatılmış bir fotoğrafını seçin veya çekin.
        </Text>

        <TouchableOpacity
          style={styles.imageSelector}
          onPress={handleImageSelection}>
          {selectedImage ? (
            <Image
              source={{uri: selectedImage}}
              style={styles.selectedImage}
              resizeMode="cover"
            />
          ) : (
            <View style={styles.placeholder}>
              <Text style={styles.placeholderText}>
                Fotoğrafı seçmek için buraya tıklayın
              </Text>
            </View>
          )}
        </TouchableOpacity>

        <Text style={styles.tip}>
          İpuçları: Fotoğraf bulanıksa, analiz sonuçları doğru olmayabilir.
        </Text>

        {loading && (
          <View style={styles.loadingContainer}>
            <ActivityIndicator size="large" color="#0000ff" />
            <Text style={styles.loadingText}>Fotoğraf yükleniyor...</Text>
          </View>
        )}
      </View>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
  },
  content: {
    flex: 1,
    padding: 20,
    alignItems: 'center',
    justifyContent: 'center',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 20,
    textAlign: 'center',
  },
  instruction: {
    fontSize: 16,
    textAlign: 'center',
    marginBottom: 20,
    color: '#333',
  },
  imageSelector: {
    width: '100%',
    height: 300,
    borderWidth: 2,
    borderColor: '#007AFF',
    borderStyle: 'dashed',
    borderRadius: 10,
    marginBottom: 20,
    overflow: 'hidden',
  },
  placeholder: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: '#f0f0f0',
  },
  placeholderText: {
    color: '#007AFF',
    fontSize: 16,
    textAlign: 'center',
  },
  selectedImage: {
    width: '100%',
    height: '100%',
  },
  tip: {
    fontSize: 14,
    color: '#666',
    textAlign: 'center',
    fontStyle: 'italic',
  },
  loadingContainer: {
    position: 'absolute',
    top: 0,
    left: 0,
    right: 0,
    bottom: 0,
    backgroundColor: 'rgba(255, 255, 255, 0.8)',
    justifyContent: 'center',
    alignItems: 'center',
  },
  loadingText: {
    marginTop: 10,
    fontSize: 16,
    color: '#333',
  },
});

export default App; 