# Let's create the code templates for the main components

# React Frontend Component - StudentForm.js
react_student_form = '''
import React, { useState } from 'react';
import axios from 'axios';

const StudentForm = ({ onStudentAdded }) => {
  const [formData, setFormData] = useState({
    name: '',
    rollNumber: '',
    mathematics: '',
    science: '',
    english: ''
  });

  const [errors, setErrors] = useState({});

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const validateForm = () => {
    const newErrors = {};
    
    if (!formData.name.trim()) newErrors.name = 'Name is required';
    if (!formData.rollNumber.trim()) newErrors.rollNumber = 'Roll number is required';
    
    ['mathematics', 'science', 'english'].forEach(subject => {
      const mark = parseInt(formData[subject]);
      if (isNaN(mark) || mark < 0 || mark > 100) {
        newErrors[subject] = 'Marks must be between 0-100';
      }
    });
    
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!validateForm()) return;
    
    try {
      const response = await axios.post('/api/students', {
        name: formData.name,
        rollNumber: formData.rollNumber,
        marks: {
          mathematics: parseInt(formData.mathematics),
          science: parseInt(formData.science),
          english: parseInt(formData.english)
        }
      });
      
      onStudentAdded(response.data);
      setFormData({
        name: '', rollNumber: '', mathematics: '', science: '', english: ''
      });
    } catch (error) {
      console.error('Error adding student:', error);
    }
  };

  return (
    <div className="card">
      <div className="card-header">
        <h3>Add New Student</h3>
      </div>
      <div className="card-body">
        <form onSubmit={handleSubmit}>
          <div className="row">
            <div className="col-md-6 mb-3">
              <label className="form-label">Student Name</label>
              <input
                type="text"
                className={`form-control ${errors.name ? 'is-invalid' : ''}`}
                name="name"
                value={formData.name}
                onChange={handleChange}
              />
              {errors.name && <div className="invalid-feedback">{errors.name}</div>}
            </div>
            
            <div className="col-md-6 mb-3">
              <label className="form-label">Roll Number</label>
              <input
                type="text"
                className={`form-control ${errors.rollNumber ? 'is-invalid' : ''}`}
                name="rollNumber"
                value={formData.rollNumber}
                onChange={handleChange}
              />
              {errors.rollNumber && <div className="invalid-feedback">{errors.rollNumber}</div>}
            </div>
          </div>
          
          <div className="row">
            <div className="col-md-4 mb-3">
              <label className="form-label">Mathematics</label>
              <input
                type="number"
                className={`form-control ${errors.mathematics ? 'is-invalid' : ''}`}
                name="mathematics"
                value={formData.mathematics}
                onChange={handleChange}
                min="0"
                max="100"
              />
              {errors.mathematics && <div className="invalid-feedback">{errors.mathematics}</div>}
            </div>
            
            <div className="col-md-4 mb-3">
              <label className="form-label">Science</label>
              <input
                type="number"
                className={`form-control ${errors.science ? 'is-invalid' : ''}`}
                name="science"
                value={formData.science}
                onChange={handleChange}
                min="0"
                max="100"
              />
              {errors.science && <div className="invalid-feedback">{errors.science}</div>}
            </div>
            
            <div className="col-md-4 mb-3">
              <label className="form-label">English</label>
              <input
                type="number"
                className={`form-control ${errors.english ? 'is-invalid' : ''}`}
                name="english"
                value={formData.english}
                onChange={handleChange}
                min="0"
                max="100"
              />
              {errors.english && <div className="invalid-feedback">{errors.english}</div>}
            </div>
          </div>
          
          <button type="submit" className="btn btn-primary">
            Add Student
          </button>
        </form>
      </div>
    </div>
  );
};

export default StudentForm;
'''

# Node.js Backend - server.js
nodejs_server = '''
const express = require('express');
const mongoose = require('mongoose');
const cors = require('cors');
const dotenv = require('dotenv');

// Import routes
const studentRoutes = require('./routes/students');
const analyticsRoutes = require('./routes/analytics');

// Load environment variables
dotenv.config();

const app = express();

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Connect to MongoDB
mongoose.connect(process.env.MONGODB_URI || 'mongodb://localhost:27017/student-grade-system', {
  useNewUrlParser: true,
  useUnifiedTopology: true,
})
.then(() => console.log('Connected to MongoDB'))
.catch((error) => console.error('MongoDB connection error:', error));

// Routes
app.use('/api/students', studentRoutes);
app.use('/api/analytics', analyticsRoutes);

// Health check endpoint
app.get('/api/health', (req, res) => {
  res.status(200).json({ 
    status: 'OK', 
    message: 'Student Grade System API is running',
    timestamp: new Date().toISOString()
  });
});

// Error handling middleware
app.use((error, req, res, next) => {
  console.error('Error:', error);
  res.status(500).json({ 
    error: 'Internal server error',
    message: error.message 
  });
});

// 404 handler
app.use('*', (req, res) => {
  res.status(404).json({ 
    error: 'Route not found',
    path: req.originalUrl 
  });
});

const PORT = process.env.PORT || 5000;

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
  console.log(`Environment: ${process.env.NODE_ENV || 'development'}`);
});

module.exports = app;
'''

# MongoDB Student Model
student_model = '''
const mongoose = require('mongoose');

const studentSchema = new mongoose.Schema({
  name: {
    type: String,
    required: [true, 'Student name is required'],
    trim: true,
    maxlength: [100, 'Name cannot exceed 100 characters']
  },
  rollNumber: {
    type: String,
    required: [true, 'Roll number is required'],
    unique: true,
    trim: true,
    maxlength: [20, 'Roll number cannot exceed 20 characters']
  },
  marks: {
    mathematics: {
      type: Number,
      required: [true, 'Mathematics marks are required'],
      min: [0, 'Marks cannot be negative'],
      max: [100, 'Marks cannot exceed 100']
    },
    science: {
      type: Number,
      required: [true, 'Science marks are required'],
      min: [0, 'Marks cannot be negative'],
      max: [100, 'Marks cannot exceed 100']
    },
    english: {
      type: Number,
      required: [true, 'English marks are required'],
      min: [0, 'Marks cannot be negative'],
      max: [100, 'Marks cannot exceed 100']
    }
  },
  average: {
    type: Number,
    default: 0
  },
  grade: {
    type: String,
    enum: ['A+', 'A', 'B+', 'B', 'C', 'D', 'F'],
    default: 'F'
  },
  percentage: {
    type: Number,
    default: 0
  }
}, {
  timestamps: true
});

// Calculate average, grade, and percentage before saving
studentSchema.pre('save', function(next) {
  const marks = [this.marks.mathematics, this.marks.science, this.marks.english];
  this.average = marks.reduce((sum, mark) => sum + mark, 0) / marks.length;
  this.percentage = this.average;
  
  // Assign grade based on average
  if (this.average >= 90) {
    this.grade = 'A+';
  } else if (this.average >= 80) {
    this.grade = 'A';
  } else if (this.average >= 70) {
    this.grade = 'B+';
  } else if (this.average >= 60) {
    this.grade = 'B';
  } else if (this.average >= 50) {
    this.grade = 'C';
  } else if (this.average >= 40) {
    this.grade = 'D';
  } else {
    this.grade = 'F';
  }
  
  next();
});

// Instance method to get formatted data
studentSchema.methods.getFormattedData = function() {
  return {
    id: this._id,
    name: this.name,
    rollNumber: this.rollNumber,
    marks: this.marks,
    average: Math.round(this.average * 100) / 100,
    grade: this.grade,
    percentage: Math.round(this.percentage * 100) / 100,
    createdAt: this.createdAt,
    updatedAt: this.updatedAt
  };
};

// Static method to get class statistics
studentSchema.statics.getClassStats = async function() {
  const students = await this.find({});
  
  if (students.length === 0) {
    return {
      totalStudents: 0,
      classAverage: 0,
      topper: null,
      gradeDistribution: {}
    };
  }
  
  const averages = students.map(s => s.average);
  const classAverage = averages.reduce((sum, avg) => sum + avg, 0) / averages.length;
  
  // Find topper
  const topper = students.reduce((top, current) => 
    current.average > top.average ? current : top
  );
  
  // Grade distribution
  const gradeDistribution = {};
  students.forEach(student => {
    gradeDistribution[student.grade] = (gradeDistribution[student.grade] || 0) + 1;
  });
  
  return {
    totalStudents: students.length,
    classAverage: Math.round(classAverage * 100) / 100,
    highestScore: Math.max(...averages),
    lowestScore: Math.min(...averages),
    topper: topper.getFormattedData(),
    gradeDistribution
  };
};

module.exports = mongoose.model('Student', studentSchema);
'''

print("Generated code templates for:")
print("1. React StudentForm Component")
print("2. Node.js Server Setup") 
print("3. MongoDB Student Model")
print("\nThese templates provide the core functionality for your Student Grade System!")