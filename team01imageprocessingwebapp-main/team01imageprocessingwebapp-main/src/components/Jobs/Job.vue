<template>
  <h1>Current Job {{ currentJob }}</h1>
  <form @submit.prevent="uploadImages" class="form-student-signup">
    <h1>Upload Images</h1>

    <!-- Dropdown for selecting items -->

    <input type="file" ref="imageInput" @change="handleImageChange" multiple accept="image/*" />

    <!-- Barcode input field, visible only when read_barcode is selected -->
    <div v-if="selectedItem === 'read_barcode'">
      <label for="barcodeInput">Enter Barcode to Match:</label>
      <input type="text" v-model="barcodeInput" id="barcodeInput" placeholder="Enter barcode here" />
    </div>

    <img
      v-if="imagePreviews.length"
      ref="mainImage"
      :src="mainImageSrc"
      alt="Main Image"
      class="main-image"
    />

    <div v-if="imagePreviews.length" class="scroll-container" ref="imageContainer">
  <div v-for="(item, index) in imagePreviews" :key="index" class="thumbnail-container">
    <img
      :src="item.imageSrc"
      @click="setMainImage(item.imageSrc)"
      class="thumbnail"
      alt="Thumbnail"
    />
    <!-- Display match status for read_barcode option -->
    <div v-if="selectedItem === 'read_barcode'" class="match-status">
      <span v-if="item.matchFound">✔️ Match</span>
      <span v-else>❌ No Match</span>
    </div>
  </div>
</div>

    <div class="submit-student-form">
      <button type="submit" class="btn-submit">Process Images:{{ selectedItem }}</button>
    </div>
    <label for="itemSelect">Select an item:</label>
    <select v-model="selectedItem" id="itemSelect">
      <option v-for="(item, index) in items" :key="index" :value="item">{{ item }}</option>
    </select>
    <!-- Download Images Button -->
    <div v-if="imagePreviews.length" class="submit-student-form">
      <button @click="downloadImages" class="btn-submit">Download Images</button>
    </div>
  </form>
  <!-- <button @click="removeImage" class="btn-submit">Remove Images</button> -->
</template>

<script setup>
import axios from 'axios'
import { ref } from 'vue'
import { useJobStore } from '../../stores/jobStore'

const jobStore = useJobStore()
const currentJob = jobStore.currentJob

// Refs to hold DOM elements
const imageInput = ref(null)
const mainImage = ref(null)
const imageContainer = ref(null)

// Reactive variables
const mainImageSrc = ref('')
const imagePreviews = ref([])
const imagesToUpload = ref([]) // Store files for upload
const selectedItem = ref('') // Store selected item
const barcodeInput = ref('') // Barcode input for read_barcode option
const items = ref(['grayscale', 'extract_red', 'detect_shapes','read_barcode'])
// Handle image selection and preview
// Function to download images
const downloadImages = () => {
  imagePreviews.value.forEach((imageSrc, index) => {
    // Create an anchor element
    const a = document.createElement('a')
    a.href = imageSrc // Use the image source as the href
    a.download = `image_${index + 1}.png` // Set the download filename
    document.body.appendChild(a)
    a.click() // Simulate a click to trigger download
    document.body.removeChild(a) // Remove the anchor element from the DOM
  })
}
const handleImageChange = (event) => {
  const files = event.target.files
  imagePreviews.value = [] // Clear previous images
  imagesToUpload.value = [] // Clear previous files to upload

  if (files.length > 0) {
    const firstFile = files[0]
    const firstReader = new FileReader()

    // Set the first selected image as the main image
    firstReader.onload = (e) => {
      mainImageSrc.value = e.target.result
    }
    firstReader.readAsDataURL(firstFile)

    // Loop through all files and create thumbnails
    for (let i = 0; i < files.length; i++) {
      const file = files[i]
      imagesToUpload.value.push(file) // Add file to the list of images to upload
      const reader = new FileReader()

      reader.onload = (e) => {
        imagePreviews.value.push(e.target.result)
      }

      reader.readAsDataURL(file)
    }
  }
}

// Set clicked thumbnail as the main image
const setMainImage = (src) => {
  mainImageSrc.value = src
}
// const removeImage=()=>
// {
//   imagesToUpload.value.pop()
//   imagePreviews.value.pop()
// }
// Function to upload images with Axios
const uploadImages = async () => {
  try {
    const formData = new FormData()

    imagesToUpload.value.forEach((image) => {
      formData.append('image', image) // Append each image file to the FormData
    })

    const params = { type: selectedItem.value };
    if (selectedItem.value === 'read_barcode' && barcodeInput.value.trim()) {
      params.user_input = barcodeInput.value.trim(); // Include barcode only if read_barcode is selected
    }
    
    const response = await axios.post('http://127.0.0.1:5000/api/v1/images', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
    params: { type: selectedItem.value, user_input: barcodeInput.value.trim() }
    });
try {
  // Some code for the upload function
  console.log('Upload successful and images displayed'); // Semicolon added here
} catch (error) {
  console.error('Upload failed:', error); // Semicolon added here
}

    // Process the response to include match information
    imagePreviews.value = response.data.map((item) => {
      return {
        imageSrc: `data:image/png;base64,${item.image}`,
        matchFound: item.match_found,
        barcodes: item.barcodes
      }
    })

    // Optionally, set the first image as the main image
    if (imagePreviews.value.length > 0) {
      mainImageSrc.value = imagePreviews.value[0]
    }

    console.log('Upload successful and images displayed')
  } catch (error) {
    console.error('Upload failed:', error)
  }
}
</script>

<style>
body {
  font-family: Arial, sans-serif;
}
.main-image {
  width: 100%;
  max-width: 500px;
  max-height: 400px;
  margin: 20px 0;
  border: 2px solid #ddd;
  border-radius: 10px;
  display: block;
  object-fit: contain;
}
.scroll-container {
  overflow-x: auto;
  white-space: nowrap;
  width: 100%;
  max-width: 500px;
  border: 1px solid #ddd;
  padding: 10px;
  border-radius: 10px;
}
.scroll-container img.thumbnail {
  max-width: 100px;
  max-height: 80px;
  margin: 5px;
  cursor: pointer;
  display: inline-block;
  border-radius: 5px;
  object-fit: cover;
}
.scroll-container img.thumbnail:hover {
  border: 2px solid #333;
}
.match-status {
  font-size: 14px;
  font-weight: bold;
  margin-top: 5px;
}

.match-status span {
  color: #28a745; /* Green for Match */
}

.match-status span:last-of-type {
  color: #dc3545; /* Red for No Match */
}
</style>
