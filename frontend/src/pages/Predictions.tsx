import React, { useState } from 'react';
import {
  Container,
  Grid,
  Paper,
  Typography,
  Card,
  CardContent,
  Box,
  Chip,
  LinearProgress,
  Button,
  Select,
  MenuItem,
  FormControl,
  InputLabel,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
} from '@mui/material';
import {
  TrendingUp as TrendingUpIcon,
  TrendingDown as TrendingDownIcon,
  TrendingFlat as TrendingFlatIcon,
} from '@mui/icons-material';
import { useQuery } from 'react-query';

function getTrendIcon(trend: string) {
  if (trend === 'increasing') return <TrendingUpIcon color="success" />;
  if (trend === 'decreasing') return <TrendingDownIcon color="error" />;
  return <TrendingFlatIcon color="info" />;
}
function getPriorityColor(weightage: number) {
  if (weightage > 10) return 'error';
  if (weightage > 5) return 'warning';
  return 'default';
}


const Predictions: React.FC = () => {
  const [selectedYear, setSelectedYear] = useState(2025);
  const [selectedSubject, setSelectedSubject] = useState('all');
  const fetchPredictions = async () => {
    let url = `/api/v1/predictions?year=${selectedYear}`;
    if (selectedSubject && selectedSubject !== 'all') url += `&subject=${selectedSubject}`;
    const res = await fetch(url);
    if (!res.ok) throw new Error('Failed to fetch predictions');
    return res.json();
  };
  const { data, isLoading, error } = useQuery(['predictions', selectedYear, selectedSubject], fetchPredictions);
  const predictions: any[] = data?.predictions || [];

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <Typography variant="h4" gutterBottom>
        Topic Predictions for GATE {selectedYear}
      </Typography>
      <Typography variant="body1" color="textSecondary" paragraph>
        AI-powered predictions based on historical trends and analysis
      </Typography>

      {/* Filters */}
      <Paper elevation={3} sx={{ p: 3, mb: 3 }}>
        <Grid container spacing={2} alignItems="center">
          <Grid item xs={12} sm={6} md={3}>
            <FormControl fullWidth>
              <InputLabel>Year</InputLabel>
              <Select
                value={selectedYear}
                label="Year"
                onChange={(e) => setSelectedYear(Number(e.target.value))}
              >
                <MenuItem value={2025}>2025</MenuItem>
                <MenuItem value={2026}>2026</MenuItem>
                <MenuItem value={2027}>2027</MenuItem>
              </Select>
            </FormControl>
          </Grid>
          <Grid item xs={12} sm={6} md={3}>
            <FormControl fullWidth>
              <InputLabel>Subject</InputLabel>
              <Select
                value={selectedSubject}
                label="Subject"
                onChange={(e) => setSelectedSubject(e.target.value)}
              >
                <MenuItem value="all">All Subjects</MenuItem>
                <MenuItem value="DSA">Data Structures & Algorithms</MenuItem>
                <MenuItem value="OS">Operating Systems</MenuItem>
                <MenuItem value="DBMS">Database Management</MenuItem>
                <MenuItem value="CN">Computer Networks</MenuItem>
              </Select>
            </FormControl>
          </Grid>
          <Grid item xs={12} sm={6} md={3}>
            <Button variant="outlined" fullWidth onClick={fetchPredictions}>
              Refresh Predictions
            </Button>
          </Grid>
        </Grid>
      </Paper>

      {/* Summary Cards */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" variant="body2">
                Total Predictions
              </Typography>
              <Typography variant="h4">{predictions.length}</Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" variant="body2">
                Avg Confidence
              </Typography>
              <Typography variant="h4">
                {predictions.length > 0
                  ? (
                      predictions.reduce((sum: number, p: any) => sum + p.confidence_score, 0) /
                      predictions.length
                    ).toFixed(0)
                  : '0'}
                %
              </Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" variant="body2">
                High Priority Topics
              </Typography>
              <Typography variant="h4">
                {predictions.filter((p: any) => p.predicted_weightage > 10).length}
              </Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" variant="body2">
                Rising Topics
              </Typography>
              <Typography variant="h4">
                {predictions.filter((p: any) => p.recent_trend === 'increasing').length}
              </Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* Predictions Table */}
      <TableContainer component={Paper} elevation={3}>
        <Table>
          <TableHead>
            <TableRow sx={{ bgcolor: 'primary.main' }}>
              <TableCell sx={{ color: 'white', fontWeight: 'bold' }}>
                Subject
              </TableCell>
              <TableCell sx={{ color: 'white', fontWeight: 'bold' }}>
                Topic
              </TableCell>
              <TableCell align="center" sx={{ color: 'white', fontWeight: 'bold' }}>
                Weightage
              </TableCell>
              <TableCell align="center" sx={{ color: 'white', fontWeight: 'bold' }}>
                Questions
              </TableCell>
              <TableCell align="center" sx={{ color: 'white', fontWeight: 'bold' }}>
                Confidence
              </TableCell>
              <TableCell align="center" sx={{ color: 'white', fontWeight: 'bold' }}>
                Trend
              </TableCell>
              <TableCell align="center" sx={{ color: 'white', fontWeight: 'bold' }}>
                Priority
              </TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {predictions.map((prediction: any) => (
              <TableRow key={prediction.id} hover>
                <TableCell>{prediction.subject}</TableCell>
                <TableCell>
                  <Typography variant="body2" fontWeight="medium">
                    {prediction.topic}
                  </Typography>
                </TableCell>
                <TableCell align="center">
                  <Typography variant="body2">
                    {prediction.predicted_weightage.toFixed(1)}%
                  </Typography>
                </TableCell>
                <TableCell align="center">
                  {prediction.predicted_question_count}
                </TableCell>
                <TableCell align="center">
                  <Box display="flex" alignItems="center" justifyContent="center">
                    <LinearProgress
                      variant="determinate"
                      value={prediction.confidence_score * 100}
                      sx={{ width: 60, mr: 1 }}
                    />
                    <Typography variant="caption">
                      {(prediction.confidence_score * 100).toFixed(0)}%
                    </Typography>
                  </Box>
                </TableCell>
                <TableCell align="center">
                  <Box display="flex" alignItems="center" justifyContent="center">
                    {getTrendIcon(prediction.recent_trend)}
                  </Box>
                </TableCell>
                <TableCell align="center">
                  <Chip
                    label={
                      prediction.predicted_weightage > 10
                        ? 'High'
                        : prediction.predicted_weightage > 5
                        ? 'Medium'
                        : 'Low'
                    }
                    color={getPriorityColor(prediction.predicted_weightage)}
                    size="small"
                  />
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Container>
  );
}

export default Predictions;
