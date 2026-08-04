export const validateEmail = (email) => {
  const pattern = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/
  return pattern.test(email)
}

export const validatePhone = (phone) => {
  const pattern = /^\+?1?\d{9,15}$/
  return pattern.test(phone)
}

export const validatePassword = (password) => {
  if (password.length < 6) {
    return { valid: false, message: 'Password must be at least 6 characters' }
  }
  return { valid: true, message: 'Password is valid' }
}

export const validateAge = (age) => {
  const ageNum = parseInt(age)
  if (isNaN(ageNum) || ageNum < 18 || ageNum > 65) {
    return { valid: false, message: 'Age must be between 18 and 65' }
  }
  return { valid: true, message: 'Age is valid' }
}

export const validateWeight = (weight) => {
  const weightNum = parseFloat(weight)
  if (isNaN(weightNum) || weightNum < 50) {
    return { valid: false, message: 'Weight must be at least 50 kg' }
  }
  return { valid: true, message: 'Weight is valid' }
}

export const validateBloodGroup = (bloodGroup) => {
  const validGroups = ['O+', 'O-', 'A+', 'A-', 'B+', 'B-', 'AB+', 'AB-']
  return validGroups.includes(bloodGroup)
}

export const validateUnits = (units) => {
  const unitsNum = parseFloat(units)
  if (isNaN(unitsNum) || unitsNum <= 0) {
    return { valid: false, message: 'Units must be greater than 0' }
  }
  return { valid: true, message: 'Units are valid' }
}
